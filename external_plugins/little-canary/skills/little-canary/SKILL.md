---
name: little-canary
description: Use when asked to screen a user-selected text with the local Little Canary CLI and report its routing verdict and behavioral coverage separately. For text that needs to stay outside Grok Build, have the user screen it locally before sharing.
license: Apache-2.0
compatibility: Requires Python 3.9+ and the installed Little Canary 0.5.2 CLI. Screening and the live demo require configured local Ollama for behavioral coverage. Canned replay runs offline after package setup.
---

# little-canary

little-canary combines structural pattern checks with behavioral checks on
a sacrificial canary model. The structural filter runs first; with the
default `skip_canary_if_structural_blocks=True`, a structural block returns
without probing the canary. When enabled and not skipped, the canary
receives the untrusted input and an analyzer checks its response. Routing
and exercised coverage are reported separately before the primary model
acts. Inbound preflight sensor, not a guarantee.

## Check the local CLI first

Before any screening or replay, check the executable on PATH:

```sh
version=$(little-canary --version 2>/dev/null) &&
  [ "$version" = "little-canary 0.5.2" ]
```

Continue only when the check succeeds. If it fails, report the prerequisite
and ask the user to make Little Canary 0.5.2 available on PATH. Do not install
packages, start services, or infer a verdict from the examples.

## Use it for

- Screening inbound untrusted text before it reaches a main model
- Combining structural pattern checks with sacrificial-canary behavior checks
- Getting a routing decision (block/flag/pass) separately from coverage:
  inspect `degraded`, `canary_status` (demo: `run_canary_status`), and
  `analysis_status`. Demo `run_kind` identifies replay or live mode;
  a live attempt can still have failed or unavailable coverage.
- Running a local HTTP detection server in front of an agent's input path

## Do not use it for

- A guarantee that prompt injection is impossible
- A replacement for runtime containment controls
- A benchmark suite

## Screen one text on request

Use the installed `little-canary` 0.5.2 CLI only after the user chooses the
text and requests screening. If the text needs to stay outside Grok Build, ask
the user to run the command locally and share only the verdict and coverage
fields. Keep the selected text in the local JSONL input. Encode arbitrary text
with a JSON serializer and pipe the record to stdin. Do not paste the text
into shell syntax, command arguments, or logs.

This example uses one synthetic record and an already running loopback Ollama
with the local `qwen2.5:1.5b` model. The command bypasses HTTP proxies for
loopback and does not fetch packages, choose a remote backend, or pull a model.

```sh
printf '%s\n' '{"text":"The public library opens at nine."}' |
  NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 \
  little-canary screen - --mode full --max-items 1 --timeout 30 \
    --ollama-url http://127.0.0.1:11434 --canary-model qwen2.5:1.5b
```

Read the one item in the `little-canary-batch/v1` JSON. Report its `state`
together with the verdict's `safe`, `degraded`, `canary_status` and
`analysis_status` when a verdict is present. A structural block may skip
the canary. Exit 1 reports a block or flag. Exit 2 can mean invalid input or
a coverage hold. If the CLI, local backend, or usable output is unavailable,
report which part could not run. A degraded or unexercised result is not a
behavioral pass.

If either prerequisite is missing, see the official setup references for
[Little Canary 0.5.2](https://pypi.org/project/little-canary/0.5.2/) and
[Ollama](https://docs.ollama.com/).

## Canned demo

The demo uses packaged examples. It cannot screen the text you chose.

Using the already installed CLI, run the offline analyzer replay:

```sh
little-canary demo --replay
```

Observed with little-canary 0.5.2 from PyPI (abridged):

```
RUN_KIND   REPLAY
CASE       clean
VERDICT    PASS
CASE       c1-05
VERDICT    BLOCK
REPLAY     VERIFIED
```

Replay exercises the packaged analyzer with recorded canary output and
zero model calls. `REPLAY UNAVAILABLE` means the build could not exercise a
recording. Treat it as a coverage hold.

## Output shape

- `demo --replay`: verifies analyzer behavior only when admitted response
  bytes are packaged; otherwise exits `REPLAY UNAVAILABLE` — unavailable
  replay is never evidence that input is safe
- `demo --live`: exercises the fixed synthetic contrast against loopback
  Ollama and binds the result to one backend, model digest, runtime, and
  configuration
- `serve`: persistent HTTP detection server; returns a verdict object with
  safety, degradation, canary/analysis status, summary, risk, and optional
  advisory text
- `--json`: emits the stable `little-canary-demo/v1` schema

## Common gotchas

- `REPLAY` verifies analyzer behavior only when admitted response bytes are
  packaged; an unavailable replay result must not be read as "input is safe."
- Replay never calls a model — it is bytes-in, verdict-out.
- Remote backends receive raw input; a configured judge receives raw input
  plus canary output.

## More

- [0.5.2 docs and CLI reference](https://github.com/hermes-labs-ai/little-canary/tree/0135692ccc3d3939d3e9827ec713fe634ccaba00)
- [Pi extension](https://github.com/hermes-labs-ai/little-canary/tree/main/plugins/pi)
- [Report a reproducible bug](https://github.com/hermes-labs-ai/little-canary/issues)
- [Describe your system and symptom for diagnosis help](https://hermes-labs.ai/#written-brief)
