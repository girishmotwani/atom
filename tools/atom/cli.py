"""Command line entry point for the atom tool."""

from __future__ import annotations

import argparse
import json
import re
import sys
from contextlib import nullcontext
from dataclasses import replace
from pathlib import Path
from typing import Sequence

from atom.check import NotAGoModuleError, run_check
from atom.context import ContextInputError, load_context_documents
from atom.module_rules import ModuleRulesInputError, capture_module_review_rules
from atom.diff import (
    DiffUnavailable,
    NoDiffSourceSelected,
    TooManyDiffSourcesSelected,
    select_source,
)
from atom.buildsystem import detect
from atom.gates import default_gates
from atom.go_selection import (
    GoToolchainConfigError, GoToolchainRequest, GoToolchainSelectionError,
    capture_go_toolchain_request,
)
from atom.index import list_spikes
from atom.invoke import (
    DEFAULT_CONCURRENCY,
    DEFAULT_RUNS,
    NoModelAvailable,
)
from atom.onboarding import OnboardingError, install_local_bundle, validate_local_bundle
from atom.pathsetup import PathSetupError, setup_user_path
from atom.pull_request import PullRequestReviewError, prepare_pull_request_review
from atom.merge import DEFAULT_PROXIMITY_WINDOW
from atom.report import (
    render_json,
    render_review_json,
    render_review_markdown,
    render_review_problems,
    render_spike_json,
    render_spike_list_json,
    render_spike_list_text,
    render_spike_text,
    render_status_json,
    render_status_problems,
    render_status_text,
    render_text,
)
from atom.review import (
    ControlToolchainError, DEFAULT_REVIEW_MODELS, SourceFingerprintError,
    ToolchainGateFailed, run_review,
)
from atom.runner import SubprocessRunner
from atom.scaffold import ScaffoldError, SlugError, scaffold_spike
from atom.ship import DEFAULT_BASE_BRANCH, PrAction, ShipRefused, run_ship
from atom.spike import NotASpikeError, run_spike
from atom.state import STATE_FILE_VERSION, Project
from atom.status import collect_status
from atom.toolchain import _go_selection_lines
from atom.storage import (
    StateFileCorrupt,
    StateFileError,
    StateWriteFailed,
    read_json,
    write_json,
)

# Exit codes are part of the contract, because `atom check` is designed to be used
# directly in a gate. 0 and 1 are verdicts about the code; 2 means the command
# itself could not run, which is a different thing a caller may want to treat
# differently from a genuine failure.
EXIT_PASSED = 0
EXIT_CHECK_FAILED = 1
EXIT_USAGE_ERROR = 2

# Where spikes live, relative to the repository root.
POC_DIRECTORY_NAME = "poc"


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments, run the requested command, and return an exit code."""

    parser = _build_parser()
    arguments = parser.parse_args(argv)

    if arguments.command == "check":
        return _run_check_command(arguments)

    if arguments.command == "poc":
        return _run_poc_command(arguments, parser)

    if arguments.command == "init":
        return _run_init_command(arguments)

    if arguments.command == "setup-path":
        return _run_setup_path_command()

    if arguments.command == "status":
        return _run_status_command(arguments)

    if arguments.command == "review":
        return _run_review_command(arguments)

    if arguments.command == "ship":
        return _run_ship_command(arguments)

    parser.print_help()
    return EXIT_USAGE_ERROR


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="atom",
        description="Atom -- prove it, describe it, then build it.",
    )
    subparsers = parser.add_subparsers(dest="command")

    check_parser = subparsers.add_parser(
        "check",
        help="Run every Go quality gate and report the result.",
    )
    check_parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Go module directory to check (default: current directory).",
    )
    check_parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON instead of text.",
    )
    check_parser.add_argument(
        "--no-race",
        action="store_true",
        help="Skip the race detector, which requires cgo and is slower.",
    )
    check_parser.add_argument(
        "--no-colour",
        action="store_true",
        help="Disable colour, for logs and pasted output.",
    )

    _add_poc_parser(subparsers)
    _add_state_parsers(subparsers)
    _add_review_parser(subparsers)
    _add_ship_parser(subparsers)
    subparsers.add_parser(
        "setup-path",
        help="Add Atom's installed commands to the Windows user PATH (opt-in).",
        description=(
            "Add Atom's installed commands to the Windows user PATH. "
            "This explicit opt-in leaves system PATH and project state unchanged."
        ),
    )

    return parser


def _run_setup_path_command() -> int:
    try:
        result = setup_user_path()
    except PathSetupError as error:
        print(f"atom setup-path: {error}", file=sys.stderr)
        return EXIT_CHECK_FAILED

    action = "Added to" if result.changed else "Already present in"
    print(f"{action} user PATH: {result.scripts_directory}")
    print("Use these commands in the current session:")
    for name in ("atom.exe", "atom-write-artifact.exe"):
        executable = str(result.scripts_directory / name).replace("'", "''")
        print(f"  & '{executable}'")
    print(
        "The current parent process PATH is unchanged. "
        "New terminals from an environment-aware launcher can use the command names."
    )
    return EXIT_PASSED


def _add_review_parser(subparsers: argparse._SubParsersAction) -> None:
    review_parser = subparsers.add_parser(
        "review",
        help="Ask several models to review a diff and merge what they agree on.",
    )

    # No default source. B104 makes choosing one explicit, because each option
    # reviews genuinely different code and a wrong guess reviews the wrong
    # thing silently.
    review_parser.add_argument(
        "--working", action="store_true",
        help="Review uncommitted changes in the working tree.",
    )
    review_parser.add_argument(
        "--staged", action="store_true",
        help="Review staged changes only.",
    )
    review_parser.add_argument(
        "--branch", metavar="REF",
        help="Review this branch's changes against REF.",
    )
    review_parser.add_argument(
        "--pr", metavar="ADO_URL",
        help="Review an Azure DevOps PR in an independent temporary checkout.",
    )
    review_parser.add_argument(
        "--model", action="append", dest="models", metavar="NAME",
        help="Model to consult; repeat for several (default: gpt-5.4 and gemini-3.8-flash).",
    )
    review_parser.add_argument(
        "--runs", type=int, default=DEFAULT_RUNS,
        help=(
            "Times to ask each model (default: %(default)s). Repetition is the "
            "confidence signal: compliance and findings both vary between runs."
        ),
    )
    review_parser.add_argument(
        "--concurrency", type=int, default=DEFAULT_CONCURRENCY,
        help="Calls to run at once (default: %(default)s).",
    )
    review_parser.add_argument(
        "--window", type=int, default=DEFAULT_PROXIMITY_WINDOW,
        help=(
            "Lines apart that findings may be and still be treated as one "
            "problem (default: %(default)s)."
        ),
    )
    review_parser.add_argument(
        "--disable-mcp-server", action="append", dest="disable_mcp_servers",
        default=[], metavar="NAME",
        help="MCP server to disable for each call; repeat for several.",
    )
    review_parser.add_argument(
        "--no-auto-update", action="store_true", default=True,
        help=(
            "Disable Copilot CLI auto-updates for probes and review calls; "
            "use its bundled version (already the default)."
        ),
    )
    review_parser.add_argument(
        "--json", action="store_true", dest="as_json",
        help="Emit machine-readable JSON instead of markdown.",
    )
    review_parser.add_argument(
        "--skip-toolchain",
        action="store_true",
        help=(
            "Do not run Go toolchain checks before review; nothing will be "
            "excluded from the models' attention."
        ),
    )
    review_parser.add_argument(
        "--strict-toolchain",
        action="store_true",
        help=(
            "Block model calls on required Go check failure "
            "(default: continue and exit nonzero)."
        ),
    )
    review_parser.add_argument(
        "--control-go-version", metavar="1.X.Y",
        help="Use this exact installed Go version as the continuation control.",
    )
    review_parser.add_argument(
        "--fixed-evidence", action="store_true",
        help="Exclude model-side tools and review only the supplied evidence.",
    )
    review_parser.add_argument(
        "--go-version", metavar="1.X.Y",
        help="Exact stable Go patch for review gates; overrides launch-module review_go_version.",
    )
    review_parser.add_argument(
        "--go-executable", type=Path, metavar="PATH",
        help="Installed direct bin/go executable; requires a configured or explicit Go version.",
    )
    review_parser.add_argument(
        "--no-module-rules", action="store_true",
        help="Do not collect the launch module's Go guide or AGENTS.md.",
    )
    review_parser.add_argument(
        "--context-file", action="append", default=[], metavar="PATH", type=Path,
        help="Explicit UTF-8 evidence document; repeat with --fixed-evidence.",
    )


def _add_state_parsers(subparsers: argparse._SubParsersAction) -> None:
    """Wire up `atom init` and `atom status`, the commands that track a project."""

    init_parser = subparsers.add_parser(
        "init",
        help="Set up Atom, or confirm an existing matching project without changes.",
        description=(
            "Capture the baseline and install Atom's complete project scaffold. "
            "A valid matching repeat is a read-only no-op; conflicting or incomplete "
            "setup is refused without changes."
        ),
    )
    init_parser.add_argument(
        "--module",
        dest="module_path",
        help="The Go module path this project builds; defaults to go.mod.",
    )
    init_parser.add_argument(
        "--force",
        action="store_true",
        help="Re-initialise deliberately, discarding recorded approvals.",
    )

    status_parser = subparsers.add_parser(
        "status",
        help="Show the current phase, recent activity, and any problems.",
    )
    status_parser.add_argument(
        "--json", action="store_true", dest="as_json", help="Emit machine-readable JSON."
    )
    status_parser.add_argument(
        "--no-colour", action="store_true", help="Disable colour."
    )


def _add_poc_parser(subparsers: argparse._SubParsersAction) -> None:
    """Wire up `atom poc new|run|list`, the commands that make spiking cheap."""

    poc_parser = subparsers.add_parser(
        "poc",
        help="Create, run and list throwaway spikes.",
        description="Run the thing before you describe it.",
    )
    poc_subparsers = poc_parser.add_subparsers(dest="poc_command")

    new_parser = poc_subparsers.add_parser("new", help="Scaffold a new spike.")
    new_parser.add_argument("slug", help="Spike name in lowercase-hyphenated form, e.g. json-streaming.")
    new_parser.add_argument(
        "--question",
        required=True,
        help="The falsifiable question this spike will answer.",
    )

    run_parser = poc_subparsers.add_parser("run", help="Vet, build and run a spike.")
    run_parser.add_argument("slug", help="Which spike to run.")
    run_parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON.")
    run_parser.add_argument("--no-colour", action="store_true", help="Disable colour.")
    run_parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="Seconds before the spike is killed (default: 300).",
    )

    list_parser = poc_subparsers.add_parser("list", help="Show every spike and its question.")
    list_parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON.")
    list_parser.add_argument("--no-colour", action="store_true", help="Disable colour.")


def _run_check_command(arguments: argparse.Namespace) -> int:
    directory = Path(arguments.directory).resolve()

    try:
        report = run_check(
            directory,
            default_gates(enable_race=not arguments.no_race),
            SubprocessRunner(),
        )
    except (NotADirectoryError, NotAGoModuleError) as error:
        # These are user mistakes, not defects. A traceback here would bury the
        # one line that actually tells the user what to do.
        print(f"atom check: {error}", file=sys.stderr)
        return EXIT_USAGE_ERROR

    if arguments.as_json:
        print(render_json(report))
    else:
        use_colour = not arguments.no_colour and sys.stdout.isatty()
        print(render_text(report, use_colour=use_colour))

    return report.exit_code


def _run_poc_command(arguments: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    """Dispatch to the poc subcommands, or show help if none was given."""

    poc_root = Path.cwd() / POC_DIRECTORY_NAME

    if arguments.poc_command == "new":
        return _run_poc_new(arguments, poc_root)
    if arguments.poc_command == "run":
        return _run_poc_run(arguments, poc_root)
    if arguments.poc_command == "list":
        return _run_poc_list(arguments, poc_root)

    parser.parse_args(["poc", "--help"])
    return EXIT_USAGE_ERROR


def _run_poc_new(arguments: argparse.Namespace, poc_root: Path) -> int:
    try:
        result = scaffold_spike(poc_root, arguments.slug, arguments.question, SubprocessRunner())
    except (SlugError, FileExistsError) as error:
        # The invocation was wrong, not the code. One line, no traceback.
        print(f"atom poc new: {error}", file=sys.stderr)
        return EXIT_USAGE_ERROR
    except ScaffoldError as error:
        print(f"atom poc new: {error}", file=sys.stderr)
        return EXIT_CHECK_FAILED

    print(f"Created spike '{result.slug}' at {result.directory}")
    for path in result.files_created:
        print(f"  {path.name}")
    print()
    print("Write the smallest program that answers the question, then:")
    print(f"  atom poc run {result.slug}")
    return EXIT_PASSED


def _run_poc_run(arguments: argparse.Namespace, poc_root: Path) -> int:
    spike_directory = poc_root / arguments.slug

    if not spike_directory.is_dir():
        print(
            f"atom poc run: no spike named '{arguments.slug}' in {poc_root}. "
            "Run `atom poc list` to see what exists.",
            file=sys.stderr,
        )
        return EXIT_USAGE_ERROR

    timeout_arguments = {} if arguments.timeout is None else {"timeout_seconds": arguments.timeout}

    try:
        result = run_spike(spike_directory, SubprocessRunner(), **timeout_arguments)
    except NotASpikeError as error:
        print(f"atom poc run: {error}", file=sys.stderr)
        return EXIT_USAGE_ERROR

    if arguments.as_json:
        print(render_spike_json(result))
    else:
        use_colour = not arguments.no_colour and sys.stdout.isatty()
        print(render_spike_text(result, use_colour=use_colour))

    # B64/B69: a spike that reached a conclusion has done its job, whatever
    # that conclusion was. A Refuted spike is the method working. Non-zero here
    # means strictly "Atom could not get an answer out of your spike" -- it did
    # not compile, it timed out, or it crashed.
    return _exit_code_for_spike(result)


def _run_poc_list(arguments: argparse.Namespace, poc_root: Path) -> int:
    summaries = list_spikes(poc_root)

    if arguments.as_json:
        print(render_spike_list_json(summaries))
    else:
        use_colour = not arguments.no_colour and sys.stdout.isatty()
        print(render_spike_list_text(summaries, use_colour=use_colour))

    # An empty list is not a failure, and neither is a broken spike showing up
    # here -- `atom check` is what fails on that. This command only reports.
    return EXIT_PASSED


def _run_init_command(arguments: argparse.Namespace) -> int:
    """Create a complete Atom project, or confirm existing setup without writes."""

    project = Project(Path.cwd())

    # A partial record still holds approvals worth preserving. Do not treat a
    # missing config or state file as permission to run first-init writers.
    if (
        project.state_directory.exists() or project.state_directory.is_symlink()
    ) and not arguments.force:
        try:
            _validate_existing_project(project, arguments.module_path)
        except (StateFileError, OnboardingError, ValueError, OSError, UnicodeError) as error:
            print(
                f"atom init: {error}\n"
                "No changes made. Repair or restore the named files, or explicitly "
                "pass --force to re-initialise and discard recorded approvals.",
                file=sys.stderr,
            )
            return EXIT_USAGE_ERROR
        print(f"Already initialised {project.state_directory}; no changes made.")
        return EXIT_PASSED

    try:
        module_path = arguments.module_path or _read_module_path(project.root)
        build_system = detect(project.root)
        baseline = None
        if (project.root / "go.mod").is_file():
            baseline = run_check(
                project.root,
                default_gates(enable_race=False),
                SubprocessRunner(),
            )
        state = project.initialise(
            module_path=module_path,
            build_command=" ".join(build_system.build_command),
            test_command=" ".join(build_system.test_command),
        )
        installed_files = install_local_bundle(project.root)
        (project.root / "specs").mkdir(exist_ok=True)
        (project.root / POC_DIRECTORY_NAME).mkdir(exist_ok=True)
        if baseline is not None:
            write_json(project.baseline_path, json.loads(render_json(baseline)))
    except (StateWriteFailed, OnboardingError, ValueError) as error:
        # B83/B83a: never claim success for work whose record was not saved,
        # and never report the failure without a route out of it.
        print(f"atom init: {error}", file=sys.stderr)
        return EXIT_CHECK_FAILED

    print(f"Initialised {project.state_directory}")
    print(f"  module:    {state.module_path}")
    print(f"  approvals: {len(state.approvals)}")
    print(f"  local instructions: {installed_files[-1]}")
    print(f"  specs:     {project.root / 'specs'}")
    print(f"  poc:       {project.root / POC_DIRECTORY_NAME}")
    print(f"  build:     {' '.join(build_system.build_command)}")
    print(f"  test:      {' '.join(build_system.test_command)}")
    print(f"             {build_system.reason}")
    if baseline is not None:
        print(f"  baseline:  {project.baseline_path}")
        print()
        print("Untouched baseline (race detector skipped):")
        print(render_text(baseline, use_colour=False))
    else:
        print("  baseline:  not captured (no go.mod)")
    print()
    # B176: init no longer announces a phase. It used to print "phase: 1
    # (not started)", which was a claim about progress made by a command that
    # has observed no progress -- and which then went stale the moment the
    # developer created a phase directory. Where the project is, is derived
    # from the filesystem now, so init points at the command that derives it.
    print("Atom derives where you are from specs/. To see it:")
    print("  atom status")
    print()
    print("Atom starts by proving things, not describing them:")
    print("  atom poc new <slug> --question \"...\"")
    return EXIT_PASSED


def _validate_existing_project(project: Project, requested_module: str | None) -> None:
    """Reject unsafe repeats without changing the forgiving status readers."""

    if not project.state_directory.is_dir():
        raise ValueError(f"{project.state_directory}: expected an Atom directory")
    for path in (project.config_path, project.state_path):
        if not path.is_file():
            raise ValueError(f"{path}: missing or not a regular file")

    config = project.load_config()
    for name in ("module_path", "build_command", "test_command"):
        value = config.get(name)
        if not isinstance(value, str) or not value.strip():
            raise StateFileCorrupt(
                f"{project.config_path}: {name} must be a nonempty string"
            )

    state = read_json(project.state_path, required_keys=("version", "approvals"))
    version = state["version"]
    if type(version) is not int or version != STATE_FILE_VERSION:
        raise StateFileCorrupt(
            f"{project.state_path}: expected state version {STATE_FILE_VERSION}, "
            f"found {version!r}"
        )
    loaded = project.load()
    if loaded.problems:
        raise StateFileCorrupt("\n".join(loaded.problems))

    recorded_module = config["module_path"]
    if requested_module is not None and requested_module != recorded_module:
        raise ValueError(
            f"--module {requested_module!r} conflicts with "
            f"{project.config_path}: {recorded_module!r}"
        )
    if (project.root / "go.mod").exists():
        detected_module = _read_module_path(project.root)
        if detected_module != recorded_module:
            raise ValueError(
                f"{project.root / 'go.mod'}: module {detected_module!r} conflicts "
                f"with {project.config_path}: {recorded_module!r}"
            )

    validate_local_bundle(project.root)


def _read_module_path(root: Path) -> str:
    """Read the module directive from the target repository's go.mod."""

    go_mod = root / "go.mod"
    if not go_mod.is_file():
        raise ValueError(
            "atom init: no go.mod found; pass --module with the module path explicitly"
        )

    for line in go_mod.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\s*module\s+(\S+)\s*$", line)
        if match:
            return match.group(1)

    raise ValueError(f"atom init: no module directive found in {go_mod}")


def _run_status_command(arguments: argparse.Namespace) -> int:
    """Report where the project is, and everything wrong with it (B93)."""

    project = Project(Path.cwd())
    report = collect_status(project)

    if arguments.as_json:
        # Emitted on both paths: a caller that asked for JSON needs parseable
        # output even when the answer is "your state file is broken".
        print(render_status_json(report))
    else:
        use_colour = not arguments.no_colour and sys.stdout.isatty()
        print(render_status_text(report, use_colour=use_colour))

    # Problems go to stderr on both paths, and appear exactly once. The answer
    # belongs on stdout so `atom status > phase.txt` captures it; the problems
    # belong on stderr so they stay visible when it is redirected.
    if report.problems:
        if arguments.as_json:
            for problem in report.problems:
                print(f"atom status: {problem}", file=sys.stderr)
        else:
            use_colour = not arguments.no_colour and sys.stderr.isatty()
            print(render_status_problems(report, use_colour=use_colour), file=sys.stderr)

    # B181 (amended): `atom status` always exits 0. It is a report, not a gate.
    # Missing artifacts are *information*, not failure -- a phase in progress is
    # the normal case, and the old behaviour (absent state file -> exit 1) is the
    # precise bug this phase exists to fix.
    #
    # The original B181 reserved non-zero for "a project root Atom cannot read at
    # all". That condition was measured to be unreachable: status takes no
    # --root, so the root is the process's cwd, which necessarily exists. Worse,
    # the only inputs that cleared it produced zero problems, so it would have
    # exited non-zero while printing nothing to explain why. A branch that cannot
    # run is not robustness; it tells a reader the program handles a case it does
    # not (F6-D6).
    #
    # The accepted cost is unchanged: `atom status` can never be a CI gate
    # asserting a phase is finished. That gate would have to decide what
    # "finished" means, and the POC proved Atom cannot compute it -- a truncated
    # four-section document passed every completeness rule tried. A gate that
    # goes green on seven stubs is worse than no gate.
    return EXIT_PASSED


def _run_review_command(arguments: argparse.Namespace) -> int:
    """Ask several models about a diff and report what they said (B103-B137)."""

    try:
        if arguments.pr is not None and (
            arguments.working or arguments.staged or arguments.branch is not None
        ):
            raise TooManyDiffSourcesSelected(
                "--pr cannot be combined with --working, --staged or --branch."
            )
        request = None if arguments.pr is not None else select_source(
            staged=arguments.staged,
            branch=arguments.branch,
            working=arguments.working,
        )
    except (NoDiffSourceSelected, TooManyDiffSourcesSelected) as error:
        print(f"atom review: {error}", file=sys.stderr)
        if isinstance(error, NoDiffSourceSelected):
            print("atom review: or choose --pr ADO_URL (an Azure DevOps pull request).", file=sys.stderr)
        return EXIT_USAGE_ERROR

    try:
        if arguments.pr is not None and (
            arguments.runs < 1 or arguments.concurrency < 1 or arguments.window < 0
        ):
            raise ValueError(
                "runs and concurrency must be at least 1; window must be zero or positive."
            )
        if arguments.context_file and not arguments.fixed_evidence:
            raise ValueError("context-file requires --fixed-evidence")
        if arguments.skip_toolchain and (
            arguments.go_version is not None or arguments.go_executable is not None
        ):
            raise ValueError("--go-version/--go-executable cannot be combined with --skip-toolchain")
        if arguments.strict_toolchain and arguments.skip_toolchain:
            raise ValueError("--strict-toolchain cannot be combined with --skip-toolchain")
        if arguments.strict_toolchain and arguments.control_go_version is not None:
            raise ValueError("--control-go-version cannot be combined with --strict-toolchain")
        if arguments.skip_toolchain and arguments.control_go_version is not None:
            raise ValueError("--control-go-version cannot be combined with --skip-toolchain")
        if arguments.control_go_version is not None:
            GoToolchainRequest(arguments.control_go_version, "cli")
            if arguments.go_version is None and arguments.go_executable is None:
                raise ValueError(
                    "--control-go-version requires --go-version or --go-executable",
                )
        launch_directory = Path.cwd()
        go_toolchain_request = capture_go_toolchain_request(
            launch_directory, version_override=arguments.go_version,
            executable_override=arguments.go_executable,
        )
        module_rules = capture_module_review_rules(
            launch_directory, enabled=not arguments.no_module_rules,
            fixed_evidence=arguments.fixed_evidence,
        )
        documents = (
            load_context_documents(arguments.context_file, launch_directory)
            if arguments.fixed_evidence else ()
        )
        runner = SubprocessRunner()
        preparation = (
            prepare_pull_request_review(arguments.pr, launch_directory, runner)
            if arguments.pr is not None else nullcontext(None)
        )
        with preparation as prepared:
            review_request = prepared.request if prepared is not None else request
            if review_request is None:
                raise PullRequestReviewError("preparation did not provide a review source")
            outcome = run_review(
                request=review_request,
                models=arguments.models or list(DEFAULT_REVIEW_MODELS),
                runner=runner,
                working_directory=(
                    prepared.working_directory if prepared is not None else launch_directory
                ),
                runs=arguments.runs,
                concurrency=arguments.concurrency,
                window=arguments.window,
                disable_mcp_servers=arguments.disable_mcp_servers,
                no_auto_update=arguments.no_auto_update,
                skip_toolchain=arguments.skip_toolchain,
                fixed_evidence=arguments.fixed_evidence,
                context_documents=documents,
                module_rules=module_rules,
                strict_toolchain=arguments.strict_toolchain,
                control_go_version=arguments.control_go_version,
                **(
                    {"go_toolchain_request": go_toolchain_request}
                    if go_toolchain_request is not None else {}
                ),
            )
            if prepared is not None:
                outcome = replace(outcome, pull_request=prepared.provenance)
    except ValueError as error:
        # Nonsensical settings are refused rather than clamped (A8): `--runs 0`
        # would otherwise produce a clean-looking review that consulted nobody.
        print(f"atom review: {error}", file=sys.stderr)
        return EXIT_USAGE_ERROR
    except (
        ModuleRulesInputError, ContextInputError, DiffUnavailable, PullRequestReviewError,
        GoToolchainConfigError, GoToolchainSelectionError, ControlToolchainError,
        SourceFingerprintError,
    ) as error:
        print(f"atom review: {error}", file=sys.stderr)
        return EXIT_CHECK_FAILED
    except NoModelAvailable as error:
        # The other door to B130. Reaching the same dangerous state through a
        # different path must not produce a less clear message, so the sentence
        # that names the confusion is attached here too.
        print(
            f"atom review: {error}\n"
            "atom review: no model returned a usable response; "
            "this is not a clean review.",
            file=sys.stderr,
        )
        return EXIT_CHECK_FAILED
    except ToolchainGateFailed as error:
        print(
            "atom review: required Go toolchain gates failed; review was not run.",
            file=sys.stderr,
        )
        for line in _go_selection_lines(error.selection):
            print(f"atom review: {line}", file=sys.stderr)
        for result in error.failures:
            print(f"atom review: {result.name}: {result.summary}", file=sys.stderr)
            if result.details.strip():
                for line in result.details.rstrip().splitlines():
                    print(f"  {line}", file=sys.stderr)
        return EXIT_CHECK_FAILED

    # The report goes to stdout on both paths so `atom review > review.md`
    # captures it; problems go to stderr so they stay visible when it is
    # redirected, and appear exactly once (B128, P3-5).
    if arguments.as_json:
        print(render_review_json(outcome))
    else:
        print(render_review_markdown(outcome))

    if outcome.toolchain.degraded:
        print(
            "atom review: degraded review; selected Go checks failed and compatible "
            "control checks passed; exit remains non-zero.",
            file=sys.stderr,
        )
    elif outcome.toolchain.blocking_failures:
        print(
            "atom review: required Go checks failed; model review continued; "
            "exit remains non-zero.",
            file=sys.stderr,
        )

    problems = render_review_problems(outcome)
    if problems:
        print(problems.rstrip(), file=sys.stderr)

    if outcome.has_no_usable_response:
        # B130. Loudly, because an empty report is indistinguishable from a
        # clean one, and this is the case where that confusion is dangerous.
        print(
            "atom review: no model returned a usable response; "
            "this is not a clean review.",
            file=sys.stderr,
        )
        return EXIT_CHECK_FAILED

    # B136: findings never change the exit code, but an incomplete review does.
    # A CI job where one model failed every run would otherwise stay green
    # forever while nobody read the banner.
    return (
        EXIT_CHECK_FAILED
        if (
            outcome.is_partial or outcome.toolchain.degraded
            or outcome.toolchain.blocking_failures
        ) else EXIT_PASSED
    )


def _exit_code_for_spike(result) -> int:
    """Translate a spike outcome into a process exit code.

    Deliberately keyed on `answered`, not `ran`. All three verdicts --
    Confirmed, Refuted, Inconclusive -- are answers and exit 0, because a spike
    that disproves an assumption has succeeded at its job. A spike that
    crashed, timed out, or never compiled produced nothing, and that is a real
    failure worth surfacing to CI.
    """

    return EXIT_PASSED if result.answered else EXIT_CHECK_FAILED


def _add_ship_parser(subparsers: argparse._SubParsersAction) -> None:
    ship_parser = subparsers.add_parser(
        "ship",
        help="Turn the current branch's finished phase into a pull request.",
    )
    ship_parser.add_argument(
        "--base", dest="base_branch", default=DEFAULT_BASE_BRANCH, metavar="REF",
        help="Branch the pull request merges into (default: %(default)s).",
    )
    ship_parser.add_argument(
        "--phase", metavar="NAME",
        help=(
            "Phase directory name, when it cannot be read from the branch "
            "(for example phase-05-ship)."
        ),
    )
    ship_parser.add_argument(
        "--title", metavar="TEXT",
        help="Pull request title (default: taken from the design spec heading).",
    )
    ship_parser.add_argument(
        "--push", action="store_true",
        help=(
            "Push the branch and set its upstream first. Required when the "
            "branch has no upstream, because gh will not push for you."
        ),
    )
    # B147a. The override is a flag rather than a prompt because ship must be
    # runnable from CI, where there is nobody to answer a prompt. It does not
    # change a word of the body: the failure is stated either way.
    ship_parser.add_argument(
        "--allow-failing-checks", action="store_true",
        help=(
            "Open the pull request even though atom check failed. The failure "
            "is recorded in the body and the command still exits non-zero."
        ),
    )
    ship_parser.add_argument(
        "--no-race", action="store_true",
        help="Skip the race detector in the fresh check, which requires cgo.",
    )


def _run_ship_command(arguments: argparse.Namespace) -> int:
    """Assemble the pull request for the current branch's phase."""

    runner = SubprocessRunner()
    gates = default_gates(enable_race=not arguments.no_race)

    try:
        outcome = run_ship(
            runner,
            Path.cwd(),
            base_branch=arguments.base_branch,
            phase=arguments.phase,
            title=arguments.title,
            push=arguments.push,
            allow_failing_checks=arguments.allow_failing_checks,
            gates=gates,
        )
    except ShipRefused as refusal:
        # B156. Every refusal -- missing gh, dirty tree, failing check -- leaves
        # by this one route, because ship reuses the existing exit scheme rather
        # than inventing a "precondition" code nobody else in the CLI speaks.
        print(f"atom ship refused: {refusal}", file=sys.stderr)
        return EXIT_CHECK_FAILED

    verb = "Opened" if outcome.pr_action is PrAction.CREATED else "Updated"
    print(f"{verb} {outcome.pr_url}")
    print(f"  phase    {outcome.phase_directory.name}")
    print(f"  commit   {outcome.commit_sha[:12]}")
    print(f"  body     {outcome.body_char_count} characters")

    if outcome.check_overridden:
        # B147b. Said plainly on stderr, and the exit code agrees with it. A run
        # that shipped over a failing gate has not passed, and neither the text
        # nor the status should let anyone believe otherwise.
        print(
            "\natom check failed and --allow-failing-checks was given. The pull "
            "request is open and states the failure; this run did not pass.",
            file=sys.stderr,
        )

    return EXIT_PASSED if outcome.succeeded else EXIT_CHECK_FAILED


# Must stay last in the module. Anything defined below this line does not exist
# yet when `python -m atom.cli` runs, because module execution reaches
# SystemExit first -- while `import atom.cli` defines everything and hides the
# problem. A whole green test suite once sat on top of exactly that bug.
if __name__ == "__main__":
    raise SystemExit(main())
