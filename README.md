# engineering-influence

**Give it an idea. Get back a book you can publish.**

Writing a book takes months. A chatbot can write you pages in minutes, but it loses track of its own earlier chapters.

**BLUF:** engineering-influence is a command, `ei`, that writes a complete non-fiction book or novel with nobody in
the loop. You get the files that KDP, Amazon's self-publishing service, asks for: the print PDF, the ebook, the covers
and the listing. A free model on your own computer does the writing, and you read the book before you upload it.

You need a terminal on macOS with [Homebrew](https://brew.sh), or on Linux with `apt-get`.

**1. Install what a book needs.** The first install downloads about 13 GB for the model and several GB for TeX, the
typesetting tools. The model uses about 13 GB of memory while it runs.

```bash
curl -fsSL https://raw.githubusercontent.com/the-vibey-project/engineering-influence/main/install.sh | sh
```

**2. Add your details.** Open `~/.config/engineering-influence/author.toml` and replace every value with your own.

**3. Check the machine.** Each `FAIL` line says what to do.

```bash
ei doctor --ready \
  --author-profile ~/.config/engineering-influence/author.toml
```

**4. Write a book.** The budget is required even with the free model, where it is only a cap.

```bash
ei book create --kind nonfiction \
  "how to keep herbs alive indoors" \
  --budget-usd 5 --out ./my-book \
  --profile ~/.config/engineering-influence/author.toml
```

The book lands in `./my-book/run/book/`. [Getting started](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/GETTING_STARTED.md) explains each step, and shows how
to preview what the installer will do.

## The idea in one minute

> **Daniel:** I have a book idea and no free months. Everyone says an AI can write it. I asked a chatbot and got
> eleven pages of mush that forgot its own first chapter.
>
> **Professor Feynman:** Of course it did. You asked one cook to make a wedding dinner in one go, from memory,
> without a kitchen. What does a real kitchen have?
>
> **Daniel:** Stations. Somebody preps, somebody cooks, somebody checks the plate before it goes out.
>
> **Professor Feynman:** That is the whole design. A book here goes through stations in order: a brief, research,
> an outline, a draft of each chapter, three editing passes, then typesetting. Each station has one job and
> writes down what it made. So what happens if the power goes out halfway through the draft?
>
> **Daniel:** You would lose the night's work. Unless the finished plates were already on the shelf.
>
> **Professor Feynman:** They are on the shelf. Run the same command with `--resume` and it starts at the next
> station. Nothing finished is cooked twice, and nothing is paid for twice.
>
> **Daniel:** And the last station is the one that checks the plate.
>
> **Professor Feynman:** It builds the real PDF and EPUB and refuses a book that does not pass. The comparison
> stops there, though: a kitchen has a chef who tastes. This has checks, not taste. A person still reads the
> book before it is published. That person is you.
>
> **Daniel:** So it is a kitchen that never loses a plate, and I am still the one who tastes the dinner.

## What you can make

Choose with `--kind`:

- **`nonfiction`**: a book argued from research. It gets three editing passes (structure, lines and copy), then a fact
  check.
- **`novel`**: a novel checked against its own notes on plot and people, called a story bible. It gets four editing
  passes: story, lines, copy and continuity.
- **`screenplay`**: a film script adapted from a folder of your notes.
- **`album`**: lyrics, a score and sheet music. With the music programs installed, you also get sung and mastered audio
  and a release package.

A non-fiction book or a novel also becomes an audiobook when the narrator is installed. The installer does not add the
narrator. Without it, you still get the book, and the run says what to install. You can
[set it up once](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/AUDIOBOOKS.md#set-it-up-once) or pass `--no-audiobook`.

## What a finished book contains

These files are in `my-book/`. In the names, `<slug>` is the book's short name.

| File | What it is |
|---|---|
| `run/book/<slug>.pdf` | The paperback's pages, set to KDP's trim, margins and gutter |
| `run/book/<slug>.epub` | The ebook, checked for structure and links |
| `run/book/<slug>-ebook.jpg` | The ebook cover |
| `run/book/<slug>-paperback-wrap.pdf` | The paperback cover, sized to the exact page count |
| `run/book/listing.md` | Title, subtitle, description and seven keywords, ready to paste |
| `run/book/MANIFEST.json` | What is in the bundle, with a checksum of every file |
| `run/audiobook/chapters/*.mp3` | The audiobook, one file per chapter |
| `run/audiobook/<title>.m4b` | The audiobook as one file |
| `run/quality-report.json` | Pass or fail, errors, warnings, and spending against the estimate |
| `src/chapter_NN.md`, `books/*.toml` | The manuscript and its settings |

To change the book, edit the manuscript or settings and rebuild with `ei book build`.
[Books and KDP](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/BOOKS_AND_KDP.md) says exactly what a KDP-ready package is.

## Stop and carry on without losing work

After a crash, a closed laptop or a model provider at capacity, carry on where the run stopped. Finished stages are never
run or paid for again.

```bash
ei book create --out ./my-book --resume
```

If the run stopped to ask for more budget, this allows the extra spend:

```bash
ei book create --out ./my-book --resume --approve-spend
```

If the run failed, fix the cause first. Then run the failed stage again, into a new folder:

```bash
ei book create --out ./my-book-2 \
  --state-dir ./my-book.state --resume
```

The exit code tells you which case you are in:

| Exit code | What happened |
|---|---|
| `0` | The book is written |
| `1` | The run failed, and what it made is kept |
| `2` | It could not start |
| `3` | It stopped to ask for more budget |

## Let Claude Code or another AI drive it

Any agent with a shell can run all of this for you. For Claude Code, add one option to the install command. It also puts
a skill, which is a file of instructions, in `~/.claude/skills/`:

```bash
curl -fsSL https://raw.githubusercontent.com/the-vibey-project/engineering-influence/main/install.sh \
  | sh -s -- --with-claude-skill
```

Then say:

> Use engineering-influence to write a non-fiction book about indoor herbs. My author profile is at
> ~/.config/engineering-influence/author.toml and the budget is 5 dollars.

The agent checks the machine, starts the run in the background and reads the exit code. It is told to ask you before it
approves any extra spend. [Driving it from an agent](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/AGENTS_DRIVING.md) has the steps for other agents.

## Connect it to your own programs

`ei book create` needs no server. The other ways in all reach the same core:

| To do this | Use |
|---|---|
| Call it from any language | [The REST API](https://github.com/the-vibey-project/engineering-influence/tree/main/examples/api) |
| Call it from Python, sync or async | [The SDK](https://github.com/the-vibey-project/engineering-influence/tree/main/examples/sdk) |
| Connect an AI host to a running stack | [The MCP server](https://github.com/the-vibey-project/engineering-influence/tree/main/examples/mcp), `ei serve mcp` over stdio |
| Receive events | [Signed webhooks](https://github.com/the-vibey-project/engineering-influence/tree/main/examples/webhooks) |
| Use an editor that speaks the Agent Client Protocol | [`ei acp`](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/INTERACTIONS.md#agent-client-protocol) over stdio |
| Watch its health, metrics and logs | [Observability examples](https://github.com/the-vibey-project/engineering-influence/tree/main/examples/observability) |

The REST API, the SDK, the MCP server and the webhooks need the stack: a database, a message broker and a worker. From
a clone of this repository, `sh examples/up.sh` starts one with generated credentials
([steps](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/GETTING_STARTED.md#run-the-stack)).

Only `ei book create` can start an album. The REST API, the SDK, MCP, ACP and `ei run create` refuse one.

## Install by hand

This installs the latest release of `ei` alone from [PyPI](https://pypi.org/project/engineering-influence/), without
the model or TeX:

```bash
uv tool install \
  "engineering-influence[runtime,publishing,mcp,audiobook]"
```

For work not yet released, add
`@ git+https://github.com/the-vibey-project/engineering-influence@develop` inside the quotes.

The words in brackets are optional extras. Besides those four, there are:

- `audio`: the narrator for Apple silicon. `audiobook` is the default narrator.
- `api`, `webhooks`, `s3` and `tracing`: the REST API, webhook delivery, S3 storage and trace export.
- `test` and `dev`: for working on the code.

No extra installs an album's programs. [Albums](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/ALBUMS.md) lists them.

## Limitations

Read these before you depend on it.

**The writing**

- **It is checked, not judged.** The [status table](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/BOOKS_AND_KDP.md#what-is-built-and-what-is-not) records one
  non-fiction book written end to end on the free local model. It records no such run for a novel or a screenplay.
- **No model has been scored** against the project's own quality bar ([Evaluation](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/EVALUATION.md)).
- **A person must read the book.** The checks catch a broken file, but they cannot catch a dull chapter.
- **A wrong fact can still pass.** The fact check accepts a claim only when it finds a quotation in a page it read. It
  softens or removes a claim no page supports, and reports it. It does not judge whether the page is right.
- **A novel's continuity pass works alone.** It re-reads each chapter against the story bible, but it is not handed the
  continuity checker's findings.

**Publishing and albums**

- **Nothing uploads to KDP**, because KDP has no publishing API. You upload the files and paste the listing.
- **No album has been sung with a real voicebank**, which is the voice a singing program uses.
- **An album needs its own programs.** Its sheet music needs LilyPond. Its audio needs FluidSynth with a SoundFont,
  DiffSinger, ffmpeg and a voice whose terms you have attested with `ei voices attest`.
- **You install those programs yourself.** The installer adds none of them and `ei doctor --ready` does not check them,
  but `ei book create --kind album` checks them before it spends anything. It looks for the voice's own files only when
  the singing starts.

**The stack**

- **A stack worker that crashes can run a stage again,** because the stack delivers each job at least once.
- **Events go to any receivers you configure** ([Webhooks](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/WEBHOOKS.md)). A run that fails sends
  `pipeline.failed`.
- **The example stack writes placeholder text.** Its compose file sets `EI_STAGE_EXECUTOR=deterministic` until you point
  it at a model. A worker started any other way uses the free local model by default.
- **`ei pipeline start` and the example MCP server only plan work.** Use `ei serve mcp` to reach the stack.
- **You upgrade the database.** Run `ei db upgrade` before you start a new release.

Smaller limits are in [Configuration](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/CONFIGURATION.md#limits-to-know).

## Documentation

Read these pages [as a website](https://the-vibey-project.github.io/engineering-influence/), or here on GitHub. The
[index](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/README.md) lists every page by audience, with the date it was last verified.

**Make something**

- [Getting started](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/GETTING_STARTED.md): install, check, write a first book, run the stack
- [Books and KDP](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/BOOKS_AND_KDP.md): the finished package, and what is not built
- [Novels](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/NOVELS.md): the stages from brief to built book
- [Audiobooks](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/AUDIOBOOKS.md): the narrator, the audio files, and the text export for Audible
- [Screenplays](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/SCREENPLAYS.md): your source and bible folders, and the card format
- [Albums](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/ALBUMS.md): from an idea to a release package
- [Research](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/RESEARCH.md): web search for the research stage
- [Skills](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/SKILLS.md), [plugins](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/PLUGINS.md) and [prompts](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/PROMPTS.md): add your own guidance to
  a stage, and how prompts are versioned

**Choose a model**

- [The local model](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/LOCAL_MODEL.md): the free one that writes by default
- [Profiles](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/MODEL_PROFILES.md), [catalog](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/MODEL_CATALOG.md) and [calls](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/MODEL_CALLS.md): choose,
  price and call a model you pay for
- [Evaluation](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/EVALUATION.md) and the [live smoke test](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/LIVE_SMOKE_TEST.md): paid runs that measure
  quality and cost

**Connect and operate**

- [Driving it from an agent](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/AGENTS_DRIVING.md): Claude Code or another model as the driver
- [Interfaces](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/INTERACTIONS.md): the reference for REST, SDK, MCP, CLI and webhooks
- [Webhooks](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/WEBHOOKS.md): the events, the signature and the delivery rules
- [Configuration](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/CONFIGURATION.md): every environment variable, security setting and limit
- [Tool lock](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/TOOL_LOCK.md): approve tool servers before a stage uses them
- [Worker image](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/WORKER_IMAGE.md): the container and its TeX tools
- [Kubernetes](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/DEPLOYMENT.md) and [minikube](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/MINIKUBE.md): run the stack on a cluster
- [Threat model](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/THREAT_MODEL.md): what is protected, from whom, and what is not
- [Troubleshooting](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/TROUBLESHOOTING.md): symptoms, causes and fixes

**Understand or change the code**

- [Architecture](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/ARCHITECTURE.md): layers, request flow, the worker and extension points
- [Compatibility](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/COMPATIBILITY.md): what is promised to callers
- [Testing](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/TESTING.md) and [test performance](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/TEST_PERFORMANCE.md): the checks, and how fast they run
- [Releasing](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/RELEASING.md): how a release is cut
- [The documentation site](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/DOCUMENTATION_SITE.md) and [how pages are written](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/STYLE.md), including who
  the Professor and Daniel are
- [Decision records](https://github.com/the-vibey-project/engineering-influence/tree/main/docs/adr), [research notes](https://github.com/the-vibey-project/engineering-influence/tree/main/docs/research) and the [changelog](https://github.com/the-vibey-project/engineering-influence/blob/main/CHANGELOG.md): why it is
  built this way, the sources and licences behind it, and what changed

## Who it is for, and how vibey fits in

The project puts its audiences in this order
([ADR 0002](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/adr/0002-audience-priority-and-sovereign-agent-doctrine.md)):

1. **Free and open-source developers** who run autonomous tools without subscriptions or telemetry walls.
2. **Freelancers** and consultants who deliver fixed-scope client projects.
3. **Universities and academia** that need open, verifiable and cited methods.
4. **Governments and militaries** that need models on isolated networks, provenance they can verify and audit trails that
   show tampering.
5. **Non-profit organizations** that need durable software within a budget.
6. **Industry teams** that need production-grade infrastructure for agents.

engineering-influence is part of the vibey ecosystem. [vibey](https://the-vibey-project.github.io/vibey/) is a free and
open-source AI principal software engineer: a copilot for your Claude Code or Codex session. The `runtime` extra installs
its Python package, `vibey-engine`.

## Get help or contribute

- [Support](https://github.com/the-vibey-project/engineering-influence/blob/main/SUPPORT.md)
- [Report a security problem privately](https://github.com/the-vibey-project/engineering-influence/blob/main/SECURITY.md)
- [Contributing](https://github.com/the-vibey-project/engineering-influence/blob/main/CONTRIBUTING.md): tests must cover every line and branch
- [Code of conduct](https://github.com/the-vibey-project/engineering-influence/blob/main/CODE_OF_CONDUCT.md)

## The book behind the project

The author's book explains the thinking behind this project. It is on Amazon:
[*Engineering Influence: A Playbook for the Remnant to Bring Christian Culture Back to America*](https://www.amazon.com/dp/B0HPWQFD3Y).

## License

MIT. See [LICENSE](https://github.com/the-vibey-project/engineering-influence/blob/main/LICENSE).

The package also ships third-party data under its own terms, kept beside each license:

- **The CMU Pronouncing Dictionary** (BSD-style), in
  `src/engineering_influence/infrastructure/pronunciation/assets/`.
- **The DejaVu, EB Garamond and Libertinus fonts** (the DejaVu license and the SIL Open Font License), in
  `src/engineering_influence/infrastructure/publishing/assets/fonts/`.

LilyPond, FluidSynth, ffmpeg and DiffSinger, the programs an album runs, keep their own licenses. You install them
separately, and this package runs them but never imports them
([ADR 0020](https://github.com/the-vibey-project/engineering-influence/blob/main/docs/adr/0020-gpl-tools-run-as-subprocesses-and-cmudict-data-is-vendored.md)). The `worker-music` image
carries their notice at `/usr/share/doc/engineering-influence-music/NOTICE`.
