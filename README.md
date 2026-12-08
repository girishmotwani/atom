# Atom - AI coding skills for Go

**Proof-first AI development for Go: runnable POCs, evidence-backed specs,
TDD, and multi-model review.**

Atom exists to stop AI agents from writing large amounts of confident code against an
imagined design.

Built for **Go developers using GitHub Copilot CLI**. Prove a risky idea before
designing it, implement behavior test-first, or review a Go change with multiple
models.

## Try Atom

Visit the [Atom website](https://girishmotwani.github.io/atom/) for an overview
and the [online Go quickstart](https://girishmotwani.github.io/atom/quickstart/).

Start with the [standalone Go quickstart](docs/quickstart.md): install isolated
Atom tools on Ubuntu/Linux, ask for a disposable expense-summary POC, and inspect
its totals and input failures. No project onboarding or full pipeline is needed.
The page includes the brief-approval, continue, and report-stop instructions.

For general prerequisites, installation, and repository onboarding, see
[Getting started](#getting-started). For a full project, use the
[workflow walkthrough](docs/workflow.md). The quickstart's observed environment
and usability limits are stated explicitly; it is not a clean-machine guarantee.

If Atom is useful to you, consider
[starring the repository](https://github.com/girishmotwani/atom).

---

## The one rule

> **Nothing gets designed until something has been proven to work.**

Unproven technical work — the project, and then each phase within it — runs the
same three beats:

```
   PROVE  ──────────▶  DESCRIBE  ──────────▶  BUILD
   (POC)               (spec)                 (TDD)
```

1. **PROVE** — a throwaway Go program that answers one uncomfortable question. Run it.
2. **DESCRIBE** — *now* write the design spec, informed by what actually happened.
3. **BUILD** — red, green, refactor, with the developer in the loop.

The evidence step is proportionate to what remains unknown. Atom explains a
recommendation and its alternative; **the developer decides**. An understood
regression can use a failing test as proof, approved evidence can be reused with
boundary validation, and documentation needs factual review rather than an
invented Go spike. Existing approval gates remain. See the
[evidence-step guidance](skills/atom/references/poc-discipline.md).

Most agent frameworks start at step 2. The design reads beautifully, the code gets
written, and the assumption underneath it turns out to be wrong three days later. Atom
front-loads that discovery into an hour of disposable code.

---

## Why the POC comes first

A design document is a prediction. A POC is an observation.

When you design first, every later artifact inherits the design's assumptions — the
spec elaborates them, the tests encode them, the implementation hardens them. By the
time reality disagrees, disagreeing is expensive.

A POC has three possible outcomes, and **all three are wins**:

| Outcome | What it means | What it saved you |
|---|---|---|
| **Confirmed** | The assumption held | You can now design on evidence instead of hope |
| **Refuted** | The assumption was wrong | The entire design you were about to write |
| **Inconclusive** | The spike missed the question | A false confidence you were about to bake in |

Atom's most valuable moment is an agent reporting *"I was wrong, here's the output."*

---

## Pipeline

```
  problem statement / MRD
        │
        ▼
  /atom:discover   interview the developer → POC Brief
        │  ◆
        ▼
  /atom:poc        throwaway Go spike, executed → POC Report
        │  ◆
        ▼
  /atom:plan       phase breakdown → Phase Plan
        │  ◆
        ▼
  ┌─ per phase ────────────────────────────────┐
  │   /atom:poc     spike this phase's risk     │
  │        ◆                                   │
  │   /atom:spec    high-level design spec      │
  │        ◆                                   │
  │   /atom:tdd     red → green → refactor      │
  │        ◆                                   │
  │   /atom:review  multi-model review          │
  └────────────────────────────────────────────┘
        │
        ▼
  /atom:ship       commit + pull request

  ◆ = gate: the agent presents, stops, and waits for you
```

| Skill | Purpose |
|---|---|
| `/atom:init` | Onboard a Go repository |
| `/atom:discover` | Vague problem → concrete, falsifiable POC Brief |
| `/atom:poc` | Build, run and evaluate a throwaway spike |
| `/atom:plan` | Break proven work into independently shippable phases |
| `/atom:spec` | High-level design spec for one phase |
| `/atom:tdd` | Implement one phase test-first |
| `/atom:review` | Multi-model review |
| `/atom:ship` | Commit and open a pull request |
| `/atom:build` | End-to-end orchestrator |

**New to Atom?** [docs/workflow.md](docs/workflow.md) walks through what happens at
each step, what you are expected to do at the gates, and what ends up on disk.

### Review one diff without adopting the pipeline

Invoke `/atom:review` directly, or ask Atom to review a local diff. No Atom
initialization, registered phase or root `go.mod` is required. The skill first
proposes the exact diff, models, probe/review budget and report locations, then
waits for approval. A review-only request stays standalone even in an Atom project.
See the [shared review-entry contract](skills/atom/references/standalone-review.md).

The existing CLI can also be called directly; this example requires replacing
MODEL_A and MODEL_B with available reviewer identifiers you have chosen:

```text
atom review --working --model MODEL_A --model MODEL_B --runs 1 --concurrency 1
```

Use `--staged` or `--branch REF` instead for those sources; `--json` selects JSON.
The CLI emits stdout. The skill saves an explicitly approved standalone bundle
such as `specs/reviews/<slug>/{review,findings,decisions}.md`, not phase state.
Missing-module tooling and absent analyzers are skipped, not passed; an exit-0
report alone does not verify code. Formatting checks selected snapshots, while
build/vet/test/race examine the working module. Standalone review ends at its
report and triage: fixes, setup and publication are separate approved work.
These are workflow instructions, not a runtime guarantee of consent or stopping.

---

## Design principles

### Readable Go, not clever Go

Atom deliberately prefers **readable and extensible** Go over maximally idiomatic Go.
When the two conflict, readability wins.

```go
// Idiomatic — fine if you already know this file.
for i, v := range s {
    if v.t > d { r = append(r, i) }
}

// Atom — obvious to someone who has never seen it.
for index, session := range activeSessions {
    if session.idleTime > idleTimeout {
        expiredIndexes = append(expiredIndexes, index)
    }
}
```

Real names, explicit control flow, a doc comment on every exported symbol explaining
*why* it exists, and inline comments wherever a competent Go developer would pause and
ask "why?". `gofmt` is still absolute — the deviations are about naming, structure and
commentary. Full rules in [go-style.md](skills/atom/references/go-style.md).

### Honest enforcement

Atom has **no hidden compliance monitor**, no fabricated consequences, no invented
authority. Frameworks that coerce agents with fictional surveillance teach them that
stated rules may be bluffs — and an agent that learns to discount one rule discounts
the rest.

Atom's gates are real and local: commands you can run, artifacts on disk, and a human
in the conversation.

```bash
atom check     # build + vet + gofmt + test + race + coverage
```

`atom review` checks formatting only for surviving changed Go files in the
selected module. It formats each whole file from the selected working-tree,
staged or committed-branch snapshot over stdin, without rewriting it. Untouched
formatting defects do not block review; a changed-file defect still does.
Reports name the checked paths and any outside-module or nested-module
exclusions. Build, vet, tests, race and optional review checks keep their existing
module-wide scope; standalone `atom check` still checks module-wide formatting.

On Windows, command execution assigns a suspended process to a private Job Object
before it runs. Remaining owned children are stopped on success, timeout or
interruption; Atom's runner is not a background-service launcher. Ownership setup
fails closed rather than running without containment. Lifecycle failures are reported
as `runner_error`, not a successful tool exit; a timeout keeps its timeout outcome
and includes any incomplete-cleanup or output diagnostics. Cleanup waits share a
two-second allowance, not a hard real-time guarantee for Windows kernel calls.
A change in job membership while collecting exit identities is reported as
incomplete cleanup, never verified completion.
POSIX commands retain their existing session/group behavior.

### The developer is a participant

Gates are conversations, not approvals of finished work. The agent asks **one question
at a time**, explores the code before asking anything, and stops at every gate — it
presents, ends its turn, and waits.

### Everything is on disk

```
.atom/          state, config, event log
specs/          briefs, POC reports, plans, design specs, test specs, findings, decisions
poc/            every spike ever run, kept as re-runnable evidence
```

Two artifacts are always written, even when empty: `findings.md` (what you saw and
chose not to fix) and `decisions.md` (every time your judgement replaced the
developer's). They exist so that judgement can be audited.

Those artifacts are also the *only* thing Atom writes outside a throwaway spike.
Atom sends their complete UTF-8 content through one narrowly approved executable:

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
@'
# Design

The complete artifact goes here.
'@ | atom-write-artifact specs/design.md
```

Copilot asks once before the first `atom-write-artifact` invocation in a repository.
Approve that command—not the broader `atom` executable—and later artifact writes are
silent. Source-code edits keep their normal approval flow.

It will write `specs/**`, `poc/**` and the replaceable `.atom/config.json`,
`.atom/state.json`, and `.atom/baseline.json` runtime files, and nothing else — not
source, tests, `.github/`, `.atom/atom/`, or the append-only `.atom/events.jsonl` audit
log. It refuses `..` traversal, absolute paths outside the repository, and any
destination reached through a symlink or Windows junction. A refusal must never be
bypassed with another command or the generic editor. The point is that the developer
never has to approve a general-purpose file editor for the whole repository just so
Atom can save a spec.

PowerShell 7 already sends native-process input as UTF-8. The explicit
`$OutputEncoding` line also protects Windows PowerShell 5.1, whose ASCII default would
silently replace non-ASCII Markdown with `?`. The writer normalizes native CRLF input
to repository-standard LF.

---

## Getting started

### Review an Azure DevOps pull request

From the corresponding **local Go module directory**, run:

```powershell
atom review --pr "https://dev.azure.com/organization/project/_git/repository/pullrequest/42"
```

This requires Git HTTPS access, an authorized Azure CLI login for read-only PR
metadata, and the existing Copilot CLI reviewer setup. Atom does not log in, install
tools, store tokens, or post comments. Both `dev.azure.com` and
`organization.visualstudio.com` PR links are supported. The local HTTPS `origin`
must match the PR repository; forks, inactive PRs, SSH origins and on-premises ADO
links are not supported by this first increment.

Atom creates a full independent temporary clone, checks out the pinned source, and
reviews its merge-base diff against the PR's **actual target branch**, not an assumed
`main`. The original branch, index and dirty files stay untouched. Reports identify
the source, fetched target, merge base and selected module. Changed files outside
that module remain in the diff, but Go checks cover only the selected module.
Cleanup is attempted on every exit; failures name the retained directory and do not
become a successful review.

**Current boundary:** normal reviews include the shared Go rules and selected
launch-module guidance described below. Automatic surrounding-code collection is
not supplied; Go checks still cover only the selected module.
Required Go checks are evidence, not a prerequisite for model review by default.
Failures remain in the report and keep the final exit nonzero. Use
`--strict-toolchain` to stop before model calls, or `--skip-toolchain` to omit checks.
Existing `--model`, `--runs`, `--concurrency`, `--window`,
`--disable-mcp-server`, `--no-auto-update`, and `--json` options apply. Choose
exactly one source: `--pr`, `--working`, `--staged`, or `--branch`.

The default workload is three reviews each from two distinct models, plus one
availability probe per model. Explicit `--model` and `--runs` overrides still apply.
Unavailable models produce partial participation, not automatic replacements.
Use repeated `--model NAME` options to select reviewers available to your Copilot
account when a default model is unavailable; Atom does not silently substitute one.
Repeated `--disable-mcp-server NAME` options exclude named custom MCP servers from
both availability probes and review calls, without changing saved configuration.
Disabling built-in MCP servers alone does not exclude custom servers.

Copilot CLI update downloads are disabled by default for every availability probe
and review call; no special flag is needed. The existing `--no-auto-update` spelling
remains compatible and idempotent. Copilot uses the version bundled
in the executable Atom launches, rather than a newer previously downloaded one;
this is not an arbitrary version pin or an offline mode. It does not disable
custom MCP servers or change saved settings. This removes an update-related startup
variable, not every possible cause of a probe timeout.

Normal reviews freeze two optional files from the **launch module root**, in order:
`.atom\atom\skills\atom\references\go-style.md` and `AGENTS.md`. Local edits apply,
including during PR review; files in the temporary checkout do not replace them.
Run from the module root: Atom does not walk ancestors, infer nested modules, follow
Markdown links, or import other instruction files. Missing sources are reported;
present but unreadable, invalid, blank, nonregular, dangling, outside-root or
duplicate-resolved sources stop review before PR preparation or model calls.

Use `--no-module-rules` for shared-rules-only review. For conflicting code-review
conventions, module `AGENTS.md` takes precedence over the initialized guide, then
shared style. This does not authorize workflow execution or change tool permissions,
output format or evidence scope. Reports include status, relative source names,
byte counts and SHA-256 digests, not captured policy text or absolute paths.
Delivery is not proof of rule compliance or improved review quality.

Review calls request structured CLI events so Atom can isolate one parent answer
from delegated replies, commentary and tool output. Atom requires successful stream
completion, then applies its existing strict findings validation. Malformed,
incomplete or ambiguous output remains an explicit partial-review failure; Atom
does not guess at JSON fragments or fall back to mixed plain text. This relies on
the CLI event contract, not a guarantee of compatibility with every CLI version.

### Exact Go for review checks

Optionally add `review_go_version` to the launch module's existing
`.atom\config.json`, preserving its other fields. For example:

```json
{
  "module_path": "example.com/service",
  "review_go_version": "1.26.9"
}
```

Only exact stable `1.X.Y` versions with X >= 21 are accepted, not minimums,
`go` prefixes, ranges or `+auto`. Override that policy for one review with:

```powershell
atom review --working --go-version 1.26.9
atom review --working --go-version 1.26.9 --go-executable "C:\Go1269\bin\go.exe"
```

`--go-executable` requires a configured or explicit version. It must identify an
already installed distribution's direct executable, not a download wrapper;
POSIX installations use their native `bin/go`. Otherwise discovery checks bounded
PATH, process GOROOT, versioned SDK and common module-cache locations. Custom
layouts may need an explicit path. Nothing is installed or silently upgraded.

CLI version wins over launch-module policy; neither `go.mod` nor ancestor config
sets a pin. Present malformed config fails explicitly, even with an override.
Policy and relative executable paths are frozen before PR preparation: target
checkout config cannot replace them. Use `--go-version` when launching PR review
from an unrelated directory.

Selected direct build/vet/test/race commands use the verified Go executable, and
changed-file formatting uses its distribution's gofmt. Pinned Makefile build/test
delegation is unsupported and stops before probes or recipes; Atom never bypasses
the recipe to claim success. Unpinned behavior is unchanged.

Child-only `GOTOOLCHAIN=local`, removed process GOROOT and selected-bin PATH leave
parent/default settings unchanged. Other project settings and normal dependency
activity remain: this is not network-free or hermetic. Advisory analyzers receive
that helper-Go environment; their own binaries/compiler internals, arbitrary
descendants and model tools are not independently pinned.

Markdown, prompts and optional `toolchain.selection` in JSON schema 3 disclose
requested/observed versions, executable identities and command evidence. Configured
pins with `--skip-toolchain`, or requests outside a root Go module, are `not_run`,
never an observed version. Explicit Go flags with `--skip-toolchain` are usage
errors. An unverifiable selected compiler or an executable identity change during
checks still blocks models. Failed required checks instead remain review evidence
and produce a nonzero exit; `--strict-toolchain` restores fail-before-models behavior.
For eligible older selected compilers, compatible control checks are diagnostic:
their failed/skipped gates or unavailable setup do not prevent review, while source
fingerprint and in-use executable integrity checks remain mandatory. Only passing
controls produce the existing degraded-review label; selected failures stay failed.

Native integration has been exercised locally on Windows. Linux/macOS native
validation remains pending CI; bounded discovery is not exhaustive SDK-manager
support.

### Opt-in fixed-evidence review

```powershell
atom review --working --fixed-evidence --context-file .\evidence\caller-contract.md
```

`--fixed-evidence` requests exclusions for all built-in, custom and MCP tools on
both probes and reviews. Observable tool activity or child-owned events invalidate
that review response; rejected options never trigger a tool-enabled fallback.
Tool exclusions do not necessarily prevent MCP startup; named custom servers still
require `--disable-mcp-server NAME` when startup isolation is needed.
This mode does not automatically collect module rules, even when those files exist;
its report records `fixed-evidence` status. Shared Go rules remain present.

Repeat `--context-file PATH` to supply caller-prepared UTF-8 documents. Each is
captured once, before PR preparation, relative to the original launch directory;
explicit absolute paths are also accepted. Missing, invalid, blank or duplicate
inputs stop the review. Atom does not discover callers, dependencies or other
context automatically. The complete diff and documents are sent without truncation
or an input-size cap; provider capacity errors remain explicit failures.

Reports identify diff-only versus diff-plus-caller-context scope and include byte
counts and SHA-256 digests, not document contents or local evidence paths.
Prompt metadata (`prompt_utf8_bytes` and `prompt_sha256` in JSON) identifies the
logical UTF-8 prompt before platform stdin normalization, not raw subprocess stdin
bytes or a verified provider request. Existing Windows transport converts physical
LF to CRLF. Individual document metadata identifies the original captured UTF-8
file bytes; JSON serialization preserves document text through this conversion.
Document provenance is **caller-supplied/unverified** and real-PR context quality
remains **unvalidated**. A successful scoped review is not a readiness certification.
The CLI exclusion mechanism was live-proven with one Gemini invocation; broader
model/version compatibility and real-PR quality require separate validation.

In both modes, structured review failures now report process-status summaries
instead of dumping raw CLI streams. Raw stdout/stderr remain available on native
`ModelRun` values for private programmatic diagnosis, not in ordinary reports.

### Install the plugin

Atom ships as a Copilot CLI plugin. Installing it once puts the `/atom` commands into
**every** repository you work in. When you onboard a Go repository, `atom init` also
captures the untouched no-race baseline, creates `specs/` and `poc/`, records the
build and test commands it exercised, and copies a self-contained instruction and
skill bundle into that repository. Later sessions do not need to read Atom's checkout
or installed-plugin directory.

The plugin installs workflow instructions, not the Python `atom` and
`atom-write-artifact` commands. `/atom:init` follows the
[bootstrap reference](skills/atom/references/bootstrap.md) to reuse working
commands or obtain approval for an isolated installation when they are missing.

Onboarding also maintains a marked `.gitignore` block for Atom's machine-local
`.atom/baseline.json`, `.atom/events.jsonl`, and `.atom/events.lock` files. Shared
configuration, gate approvals, and the local instruction bundle remain tracked.
Repositories that already committed one of the generated files need a one-time
`git rm --cached <path>` for that specific file; onboarding never changes the Git
index automatically.

> Atom is public at [girishmotwani/atom](https://github.com/girishmotwani/atom).
> Installation does not require access to a private repository.

```bash
copilot plugin marketplace add girishmotwani/atom
copilot plugin install atom@atom
```

Inspect the discovered entries in the client you actually use. The plugin declares
twelve Atom entries — the nine beats plus `/atom:start`, `/atom-status` and
`/atom-check`:

```bash
copilot skill list
```

Discovery is not proof of interactive alias acceptance in every client version.
If a documented alias is unknown, verify the active session's identity rather than
the version of another executable. Name the intended available skill in ordinary
language if necessary; do not silently substitute another beat.

The documented command surface inside Copilot CLI, alongside built-ins like `/model`:

| Command | Beat |
|---|---|
| `/atom:start` | Describe what you want to build; Atom picks the right beat |
| `/atom:discover` | Turn a vague goal into one falsifiable question |
| `/atom:poc` | Build a disposable Go spike that answers it |
| `/atom:plan` | Break proven work into independently shippable phases |
| `/atom:spec` | Turn the POC's verdict into a design spec |
| `/atom:tdd` | Derive the test spec, then red-green |
| `/atom:review` | Multi-model review of the diff |
| `/atom:ship` | Commit, branch, pull request |
| `/atom:init` | Scaffold project state in a Go repo |
| `/atom-status` | Show the current phase, what exists, what is missing |
| `/atom-check` | Run every Go quality gate and explain failures |
| `/atom:build` | Run the whole loop end to end |

> Install from the marketplace, not directly from the repository URL. Copilot CLI has
> deprecated direct repo, URL and local-path installs, and will only support
> `plugin@marketplace` in a future release.

### Onboard a Go repository

Open a Copilot CLI session in the repository you want to onboard and type one command:

```
/atom:init
```

This starts the workflow; respond to prerequisite and permission questions before
work continues.

`/atom:init` can start without `go.mod`. It proposes the module, files, commands,
onboarding effects and generated outputs, then waits for approval. Refusal leaves
the target unchanged; revised proposals need renewed approval.
For onboarding, both Atom command roles must work before the final proposal or
setup writes. Go-only setup skips Atom bootstrap, commands and verification.
Missing tools or PATH changes need separate consent; existing files are preserved.

Module-only setup may finish with failing no-package checks. Atom reports setup
separately from application readiness, adds no unapproved source, and stops after
setup-only requests. See the [setup contract and evidence limits](specs/atom-v1-improvements/phase-04-entry-points/design-spec.md).

**What you will be asked to approve.** Read-only discovery can still require normal
command approval. Atom checks availability before invoking tools. Missing system
prerequisites receive an explanation and a request to supply them. Only confirmed
missing Atom commands on Linux, with an absent destination and safe ancestors, can
lead to an installation-consent question; other platforms need an agreed isolated
setup. Healthy tools outside PATH are reused. A found but broken or unsafe
installation stops with its actual diagnostic. The active client must meet the
supported minimum; switching/updating it is a separate user decision, not an
automatic fix.

Installation consent does not approve `atom init`, later artifact writes or the
optional Windows PATH change. Prompt counts depend on the environment and client
permissions, not a fixed approval budget.

A historical run needed **three approvals, no denials, and no file-write prompts**.
That is evidence for its captured setup, not a promise about this discovery flow.
Its original approval ledger remains in
[specs/onboarding-workflow/interactions.md](specs/onboarding-workflow/interactions.md).

**State writes belong to the init approval.** `.atom/state.json`,
`.atom/baseline.json`, `.atom/config.json` and the event log are written inside
`atom init`, not through separate generic file edits. Its approval does not cover
later guarded artifact writes or installation updates.

**What one `atom init` leaves behind:**

```
.atom/config.json        module path, plus the build and test commands it just exercised
                         (`make build` / `make test` when a Makefile defines them)
.atom/state.json         pipeline and phase state
.atom/baseline.json      the untouched no-race gate result, captured before anything changed
.atom/events.jsonl       structured event log
.atom/atom/              self-contained instruction and skill bundle
.github/copilot-instructions.md
specs/                   design artifacts
poc/                     throwaway spikes
.gitignore               a marked block for the machine-local files above
```

**A repository's own Makefile wins.** If `make` is installed and the Makefile defines a
`build` or `test` target, `atom init` and `atom check` run `make build` / `make test`
instead of the Go defaults — a project that declares how it is built usually encodes
build tags, ldflags or code generation that `go build ./...` would skip. Each target is
decided on its own, so a Makefile that builds but does not test delegates only the build.
Vet, format and the race detector stay Go-native: there is no conventional target for
them, and the format gate reads its verdict from `gofmt`'s stdout rather than an exit
code, so delegating it would hide the filenames it exists to report. `atom init` prints
the commands it chose and why, and records them in `.atom/config.json`.

**A red baseline does not stop onboarding.** `atom init` records the result it found
and moves on, so you can onboard a repository whose gates are already failing and see
exactly what was broken before Atom touched it.

**Repeating `atom init` is read-only when setup is valid and matching.** It returns 0
with an explicit no-op message, without rerunning the baseline, resetting approvals,
refreshing instructions, appending events, or changing files and timestamps. Custom
build/test commands are preserved. Machine-local baseline and event files, and empty
`specs/` and `poc/` directories, may be absent on a fresh clone.

Conflicting module requests and incomplete or corrupt shared setup return a nonzero
error without changes. Restore or repair the named files; do not use `--force` as a
repeat-call workaround. Explicit `atom init --force` deliberately reinstalls setup and
discards recorded approvals.

**Confirm it worked** by reading `.atom/baseline.json` and `.atom/config.json`, or by
running `/atom-status`. Both are read-only. After a no-op, the baseline may be absent;
the command has validated the shared setup structurally, not captured a new baseline
or upgraded the local bundle.

### Installing and updating as Atom evolves

Installing copies Atom into `~/.copilot/installed-plugins/atom/atom`. That copy is a
**snapshot, not a live link** — it has no `.git` inside it and does not track the source.
New bits never arrive on their own, so this is the command that matters:

```bash
copilot plugin update atom@atom         # one plugin
copilot plugin update --all             # everything installed
```

**Know what you are updating *from* before you run it.** A plugin updates from the
marketplace it was installed from, which is not necessarily the copy you are editing:

```bash
copilot plugin marketplace list
```

That distinction gives two different workflows:

| You are | Marketplace points at | To get new bits |
|---|---|---|
| **Using** Atom | `girishmotwani/atom` on GitHub | `copilot plugin update atom@atom` |
| **Developing** Atom | your local clone | same command — no push required |

To develop against your own clone, point the marketplace at it with an **absolute** path
(a relative path is parsed as `owner/repo`) and reinstall:

```bash
copilot plugin marketplace add /absolute/path/to/atom
copilot plugin update atom@atom
```

Because the marketplace is a local directory, this picks up committed changes without
pushing anything.

> **Do not develop with `--plugin-dir`.** Live-loading from a directory silently fails to
> load the plugin in some sessions, which is exactly how this README once reported a
> bogus 33% routing figure — two thirds of those "failures" were sessions with no Atom
> loaded at all. Installed properly the problem disappears. The evidence is in
> [the routing POC](poc/atom-routing-rules/results.md).

When publishing a change for other people, bump the version in **both** `plugin.json` and
`.github/plugin/marketplace.json` — they must agree — and push before asking anyone to
update.

Confirm the update actually landed, rather than assuming:

```bash
copilot plugin list                     # shows the installed version
```

### Uninstall the plugin

Use the same Copilot executable and profile you used to install Atom. If you used
an isolated `COPILOT_HOME`, select that profile before running this command so you
do not target your default installation:

```bash
copilot plugin uninstall atom@atom
```

This removes the plugin and its associated skills, not the separately installed
Python `atom` and `atom-write-artifact` tools. It is not a repository rollback:
keep your `specs/`, `poc/`, project work and repository-local instruction bundle.
Managing those files or the separate Python environment is a separate decision.

### Run it

The Python `atom` command runs the Go gates and tracks phase state. When a beat
needs tooling, it reuses healthy working forms, including those outside PATH.
Missing system prerequisites are yours to supply; the guided Atom installation
recipe is Linux-only and requires consent. Other platforms need an agreed
isolated setup. Broken or unsafe installations are reported and left unchanged;
installation is not automatic.

`/atom:start` can recommend approved repository setup when that is your goal; it
does not silently scaffold every repository it encounters.

For a new feature, use the available Atom discover skill to scope what you want:

```
/atom:discover add topic-based routing to the event bus
```

This is the documented alias, not proof it is registered in every client. If it is
unknown, name the available discover skill in ordinary language and verify the
active session's client rather than guessing aliases or reinstalling.

For existing work, the available Atom start skill identifies missing pipeline
artifacts and recommends the next beat; `/atom:start` is its documented alias.
Discovery scopes the riskiest unknown before any spike is approved or run.

A session then walks the beats, and you can check in at any point:

```
/atom:discover        scope one falsifiable question
/atom:poc             build the spike, grade it against the thresholds
/atom:plan            break proven work into phases
/atom:spec            design spec for this phase
/atom:tdd             test spec, then red-green
/atom-check           are the Go gates green?
/atom:review          second opinion on the diff
/atom:ship            commit, branch, pull request

/atom-status          where am I, and what is missing?
```

`/atom-status` and `/atom-check` are safe to run at any time — they report and never
change your code.

### Prose routing and documented slash commands

Atom's skills carry routing keywords, so you can describe what you want in plain
English and ask Copilot to select the matching available skill.

Measured over 25 trials from a clean directory, with prompts that never name a skill,
a slash command, or Atom: a plain-English prompt loaded the right skill **25 times out
of 25**. It never once chose the wrong beat, and never answered from the one-line
description without loading the workflow behind it.

That number replaces an earlier 33% figure quoted here. The 33% was real but
misleading — it was measured with the plugin *live-loaded* from a local directory, a
development-only mode that silently drops the plugin in some sessions. Two thirds of
those "routing failures" were sessions with no Atom plugin loaded at all. Installed
normally, as the step above does it, the problem does not occur.

These results support prose routing in that tested setup, not every client or
prompt. A recognized slash command names a beat explicitly, but its registration
still depends on the active client. Full numbers, the correction, and the method
are in [the routing POC](poc/atom-routing-rules/results.md).

If you are extending Atom itself rather than using it, [AGENTS.md](AGENTS.md) documents
the same rules for agents working inside this repository.

### If setup goes wrong

**`Repository not found` when adding the marketplace.** Verify that the command uses
`girishmotwani/atom` and that Git can reach GitHub. The repository is public; do not
assume this error means private-repository access is required. Report the exact
failure instead of retrying an unchanged command. If you already have a clone,
you can point the marketplace at it directly with
`copilot plugin marketplace add /absolute/path/to/atom`. The path must be absolute; a
relative one is parsed as `owner/repo`.

**Installing the `atom` command by hand.** The first beat that needs it checks for
working forms. Missing system prerequisites must be supplied first. Guided
installation of missing Atom commands is consent-gated and Linux-only; other
platforms require an agreed isolated setup. It never installs over a healthy or
broken package as a PATH fix. To install it yourself, or to keep it off your
system Python:

```bash
python -m venv .venv                # optional; deleting .venv undoes everything
source .venv/bin/activate           # macOS / Linux
.venv\Scripts\Activate.ps1          # Windows

pip install "git+https://github.com/girishmotwani/atom.git#subdirectory=tools"
atom --help
```

A virtual environment has to be activated in each new terminal.

**`atom` or `atom-write-artifact` installs, then reports "not found".**
`pip install --user` puts both executables in a directory Windows may not search, and a
terminal that was already open copied its environment at launch, so it cannot see a
later PATH change. On Windows, opt into a one-time setup using the working Python
package:

```powershell
python -m atom.cli setup-path
```

This finds both installed executables, adds their Scripts directory to your **user**
PATH without changing existing entries or system PATH, and notifies Windows.
It is safe to run again: an equivalent existing entry is not rewritten.
The current parent process still has its old PATH, so use the absolute PowerShell
commands printed by setup for the rest of this session. A new terminal launched
with the refreshed environment can use `atom` and `atom-write-artifact` by name.
Ordinary `atom init` never opts into this persistent change automatically.

Without the opt-in, bootstrap can use `python -m atom.cli` and
`python -m atom.artifact_cli` as temporary fallbacks. Approving the dedicated writer
executable is narrower than approving `python`, so prefer the writer path printed by
setup rather than broadening executable permissions.

Do not use `setx PATH "%PATH%;..."` to do that. `%PATH%` expands to the *merged* machine
and user value and `setx` truncates at 1024 characters, so on a typical workstation it
silently destroys part of the PATH it was asked to extend.

**Working on Atom itself?** Install from your clone so edits take effect without
reinstalling: `pip install -e ./tools`.

### Recommended model

Atom's loop is heavy on judgement — deciding whether a POC actually answered its
question, whether a design follows from evidence, whether a test failure is a code
defect or a test defect.

**HydraFusion** in GitHub Copilot CLI suits this well. It is not a single model but a
multi-model orchestration layer that routes each task through single, cascade or
critique workflows across providers.

```
/update
/experimental on
/model          → HydraFusion (Research Preview)
```

Fallbacks and role guidance in
[model-guidance.md](skills/atom/references/model-guidance.md).

---

## Requirements

| Tool | Version | For |
|---|---|---|
| Copilot CLI | ≥ 1.0.89 | the plugin and the `/atom` commands |
| Go | ≥ 1.21 | everything |
| Python | ≥ 3.10 | the `atom` CLI |
| git | any | installing Atom, and `/atom:ship` |
| gh | any | pull requests (optional) |

Go is the **target** language. Python is the **tooling** language. Atom never asks you
to write or run PowerShell.

---

## Atom is its own worked example

The `atom` CLI was built with Atom.

`specs/atom-cli/` contains the real POC brief, the real POC report with verbatim
terminal output, the phase plan and the design specs. `poc/module-isolation/` contains
the actual spike — and you can still run it.

That spike asked whether a throwaway module under `poc/` could break the parent build.
The answer was no, which validated the design. It also **refuted** a smaller assumption
along the way: Go writes compile errors to stderr, so capturing stdout alone would have
shown POC failures to developers as silent success. That is a bug that never shipped,
because a disposable program found it before a design was written around it.

---

## License

MIT — see [LICENSE](LICENSE).
