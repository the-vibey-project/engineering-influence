# Changelog fragments

Two pull requests that both edit `CHANGELOG.md` get in each other's way. So a pull request that changes behaviour adds a
small file here, called a fragment, and leaves `CHANGELOG.md` alone.

## Add a fragment

Name the file `<short-slug>.md`. Write one paragraph in it: the text of one changelog bullet, with no leading `- `.

## What happens at a release

Before the release merge to `main`, run:

```bash
uv run python scripts/fold_changelog.py <version>
```

This moves every fragment into a `## <version>` section of `CHANGELOG.md` and deletes the fragment files. The release
guard refuses a release while fragments remain. The reasons are in `docs/adr/0005-release-flow-and-changelog-fragments.md`.
