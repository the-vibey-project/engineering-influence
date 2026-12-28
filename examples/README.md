# Examples

**BLUF:** These examples show the ways to run and connect to engineering-influence. They are real shell commands, HTTP requests,
Python SDK calls, an MCP client and a webhook server, and none is a mock. The test suite (`tests/e2e/test_examples.py`) runs
every script, so a command you copy from this page works. Most need the stack, and `sh examples/up.sh` starts one with generated credentials. To write a book
you need none of this: see [Getting started](../docs/GETTING_STARTED.md).

## Why you can trust these

> **Daniel:** Every project has an examples folder. In my experience half of them stopped working two releases
> ago and nobody noticed.
>
> **Professor Feynman:** Why did nobody notice?
>
> **Daniel:** Because nothing ran them. They are photographs of code that worked once.
>
> **Professor Feynman:** So what would make an example a window instead of a photograph?
>
> **Daniel:** If the build ran it. If it broke, the build would break.
>
> **Professor Feynman:** That is the rule here: `tests/e2e/test_examples.py` runs each script and checks what it
> prints. One caution. They prove the plumbing: a request goes in, a job comes out, a signature verifies. The
> example worker writes placeholder text, so they do not show you a book.
>
> **Daniel:** Plumbing here, books in Getting started. I will keep the two apart.

## Find an example

| File | What it is |
|---|---|
| `cli/run.sh` | The `ei` command in a terminal |
| `api/start_pipeline.py` | REST with Python `requests` |
| `api/run.sh` | REST with curl |
| `sdk/sync_client.py` | The Python SDK, synchronous |
| `sdk/async_client.py` | The Python SDK, asynchronous: three pipelines at once |
| `mcp/server.py` | The MCP server over stdio |
| `mcp/client.py` | An MCP client that spawns the server and calls its tool |
| `webhooks/receiver.py` | A standard-library receiver that verifies signature, time and replay |
| `webhooks/send_event.py` | Sends valid, replayed, tampered and stale deliveries |
| `observability/scrape.py` | Health, correlation id and Prometheus metrics |
| `sample_project/` | The project every example sends |

These files run the stack:

| File | What it is |
|---|---|
| `up.sh`, `down.sh` | Start and stop the stack with generated credentials |
| `.env.example` | A template for `examples/.env`, to fill in by hand instead |
| `docker-compose.yml` | Postgres, RabbitMQ, a one-shot migrate step, API and worker |
| `docker-compose.tex.yml` | An override whose worker has TeX, so `build` can make the book |
| `compose_smoke.sh` | The end-to-end check CI uses: the curl example against the full stack |

These are files to copy, not scripts, so no test runs them:

| File | What it is |
|---|---|
| `searxng/` | A local web search for the research stage |
| `author-profile.example.toml` | A starter author profile: change every value |
| `claude-code/` | The skill that lets Claude Code write a book with `ei` |

The compose file has no default credentials.

## Run against the stack

Start the stack, then load its settings (`EI_BASE_URL`, `EI_API_KEY` and `EI_WEBHOOK_SECRET`) into your shell. The first
run creates `examples/.env`.

```bash
sh examples/up.sh
set -a; . examples/.env; set +a
```

These examples need the stack and `EI_API_KEY`:

| Example | Command |
|---|---|
| REST (`requests`) | `uv run examples/api/start_pipeline.py` |
| REST (curl) | `sh examples/api/run.sh` |
| SDK, sync | `uv run python examples/sdk/sync_client.py` |
| SDK, async | `uv run python examples/sdk/async_client.py` |
| Observability | `uv run examples/observability/scrape.py` |

Before an SDK example, run `uv sync --extra test`.

The three scripts that import nothing from this package (`api/start_pipeline.py`, `webhooks/send_event.py` and
`observability/scrape.py`) declare their one dependency inline ([PEP 723](https://peps.python.org/pep-0723/)). So
`uv run <script>` works from anywhere.

## Run without the stack

For MCP:

```bash
uv sync --extra test
uv run python examples/mcp/client.py
```

For the CLI:

```bash
uv sync --extra runtime --extra api --extra publishing
EI="uv run ei" sh examples/cli/run.sh
```

## Settings the scripts read

| Variable | Default |
|---|---|
| `EI_BASE_URL` | `http://127.0.0.1:8000` |
| `EI_API_KEY` | none |
| `EI_WEBHOOK_SECRET` | none |
| `EI_RECEIVER_PORT` | `9000` |
| `EI_RECEIVER_URL` | `http://127.0.0.1:9000/` |

A script that needs a credential and does not find it exits with status 2 and says which variable.

## Webhooks

Use two terminals with the same secret. In the first, start the receiver:

```bash
set -a; . examples/.env; set +a
python3 examples/webhooks/receiver.py
```

In the second, send the events:

```bash
set -a; . examples/.env; set +a
uv run examples/webhooks/send_event.py
```

The sender prints:

```text
first delivery: 202 accepted
replay of the same delivery: 409 replayed
tampered body: 401 bad_signature
an hour old: 401 stale_timestamp
```

The sender reproduces the worker's request, so you can build and test a receiver without a stack. The signature format is
in [docs/INTERACTIONS.md](../docs/INTERACTIONS.md#webhooks).

On a real stack, the worker sends these for the runs it advances ([WEBHOOKS.md](../docs/WEBHOOKS.md)). A run made with
`ei book create` sends none.

## What these do not cover

`ei pipeline start` and the example MCP server (`examples/mcp/server.py`) use in-memory adapters. They validate and plan,
but they do not queue work on the stack. To run work on the stack, use REST, the SDK or `ei serve mcp`.

## Stop the stack

```bash
sh examples/down.sh --volumes
```

`--volumes` also deletes the Postgres and RabbitMQ data. Leave it out to keep them.
