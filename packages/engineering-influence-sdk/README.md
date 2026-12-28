# engineering-influence-sdk

**BLUF:** This is a small typed Python client for the REST API of a running engineering-influence stack. Use it to start
a book run, watch it, answer its request for more budget, and download what it made. It has a sync and an async client
with the same methods.

To write one book on your own machine you do not need this. Use the `ei book create` command.

[engineering-influence](https://github.com/the-vibey-project/engineering-influence) turns an idea into a finished work
with nobody in the loop. It makes a KDP-ready book (non-fiction or a novel, with an audiobook), a screenplay, or an album
with sheet music and a release package. This client starts and follows runs on a stack you run yourself.

## Start a run and download the book

```python
from engineering_influence_sdk import EngineeringInfluenceClient

client = EngineeringInfluenceClient(
    "http://127.0.0.1:8000", api_key="..."
)
run = client.create_run(
    {
        "schema_version": 1,
        "kind": "nonfiction",
        "idea": "Windowsill herbs",
        "budget_micro_usd": 5000000,
    }
)

# status, stage, budget and the names of its artifacts
status = client.get_run(run["run_id"])

# bytes, once the run has built it
pdf = client.get_artifact(run["run_id"], "book/my-book.pdf")
client.close()
```

## Other methods

- `list_runs`, `resume_run` and `cancel_run` manage runs.
- `grant_run` and `deny_run` answer a run's request for more budget.
- `start_pipeline` starts the older, experimental stage pipeline.

`AsyncEngineeringInfluenceClient` has the same methods, awaited.

The key is sent as `Authorization: Bearer <key>`. Any answer that is not 2xx raises `httpx.HTTPStatusError`.

## Limits

**You cannot start an album through the API or this client.** The stack refuses an album brief with
`RUN_KIND_UNSUPPORTED`. Only the `ei book create` command can start one.

Requires Python 3.12 or newer. Licensed under MIT.
