# Codetags Convention

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24921787.svg)](https://doi.org/10.5281/zenodo.24921787)

A convention for codetags (`TODO`, `FIXME`, `CONTINUE` ...) that

* can be parsed line by line like structured log lines,
* never collide with the syntax of the host language,
* and provoke an error when they slip out of a comment.

It builds on [PEP 350](https://peps.python.org/pep-0350/) and adds a resume
marker `[CONTINUE]` for "this is where I stopped".

**Current version: 1.0.0**. The full text is in [CONVENTION.md](CONVENTION.md).

## Why

Every code base has TODOs, but rarely two in the same spelling: `TODO:`,
`%TODO%`, `__TODO__`, `**TODO**`, `XXX`. These spellings collide with Markdown
bold, Windows variables, YAML directives, Python dunder names or SQL wildcards.
No tool can collect them reliably.

## Why codetags if there is git?

Most teams document their code changes with git: commit messages, `git blame`,
pull requests and issue trackers. Codetags do not replace any of these. They
cover what git cannot:

* **Git records the past, codetags mark what is still open.** A commit message
  says what was changed and why. It cannot say that a function still lacks
  error handling, that a query returns duplicates, or that a value only works
  for one country. That knowledge belongs to the code as it is now, not to the
  change that produced it.
* **Codetags stand where the reader looks.** Nobody reads the history of every
  line before editing it. A `[CAVEAT]` or `[PORT]` directly above the code is
  seen at the right moment. A ticket in a tracker is not, and its line
  reference goes stale as the code moves. A codetag moves with the code; the
  field `TICKET` links both.
* **Work in progress is not committed yet.** `[CONTINUE]` marks where you
  stopped before a break, in the working copy, before any commit exists.
  In release mode, the linter (section 8.1, planned for 1.1.0) makes sure
  no `CONTINUE`, `FIXME`, `URGENT` or `BUG` codetag reaches a release.
* **Not every file lives in a repository.** SPSS syntax, LaTeX manuscripts,
  configuration files on servers and analysis scripts are often edited outside
  git. Codetags work there too.

Git and codetags complement each other: a completed codetag is deleted
(rule R11), and git keeps its history.

## Syntax at a glance

```
<comment> [TAG] !<AUTHOR>@<YYYY-MM-DD-HHMM> {KEY=value; KEY=value} $ <message>
<comment> + <continuation>
```

| Character | Element      | Required |
|-----------|--------------|----------|
| `[ ]`     | Tag          | yes      |
| `!`       | Author code  | yes      |
| `@`       | Created (local time) | yes |
| `{ }`     | Fields       | no       |
| `$`       | Message      | yes      |
| `+`       | Continuation | no       |

```python
# [TODO] !AB12CD@2026-12-03-1405 $ Handle empty input files
# [TODO] !AB12CD@2026-12-03-1410 {ASSIGNEE=CD34EF; DUE=2026-12-31; PRIORITY=HIGH} $ Rework retry logic
```

```sql
-- [FIXME] !AB12CD@2026-12-03-1430 {TICKET=GH-42} $ Join returns duplicates
```

```markdown
<!-- [CONTINUE] !AB12CD@2026-12-03-1450 $ Write the interpretation of table 3 -->
```

## Tags

`TODO` `CONTINUE` `FIXME` `BUG` `NOBUG` `URGENT` `HACK` `PORT` `CAVEAT`
`QUESTION` `NOTE` `IDEA` `ENHANCEMENT` `REQUIREMENT` `DOCUMENT` `REFERENCE`
`GLOSSARY` `FAQ` `CREDIT` `MATURITY` `REVIEWED`

Only these tags are valid. Tag names and field values never equal a log level
name (`DEBUG`, `WARNING`, `CRITICAL`, `ALERT` ...), so codetags and log lines
stay separable. See [CONVENTION.md](CONVENTION.md), sections 3 and 7.

## Fields

`ASSIGNEE` `DUE` `PRIORITY` `TICKET` `CATEGORY` `STATUS` `ITERATION`
`RELEASE` `BLOCK` `TZ`. See [CONVENTION.md](CONVENTION.md), section 4.

## Provoked errors

`[`, `!` and `{` at the start of a line are invalid code in most languages. A
codetag outside a comment therefore raises a `SyntaxError` in Python, aborts a
Bash script with `set -e`, and breaks YAML, TOML and SQL parsing. For INI,
Markdown, LaTeX and plain text only a linter detects the mistake. See
[CONVENTION.md](CONVENTION.md), section 6.

## Examples

* [`examples/valid/`](examples/valid/): one file per language
  (Python, Bash, SQL, YAML, Markdown, LaTeX, SPSS, JavaScript)
* [`examples/invalid/`](examples/invalid/): typical mistakes

## Tools

Planned for version 1.1.0:

* `codetag-lint`: linter and pre-commit hook
* VS Code snippets
* `codetag-export`: export to CSV and SQLite

## Versioning and contributing

The convention follows [Semantic Versioning](https://semver.org/). Changes are
listed in [CHANGELOG.md](CHANGELOG.md). Proposals for new tags or fields are
welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

* Documents (this README, `CONVENTION.md`, examples):
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [LICENSE](LICENSE)
* Tools (from version 1.1.0, in `tools/`): MIT

Copyright (c) 2026 Georg Maubach (RF17DA)

When you reuse or adapt the convention, please attribute it like this:

> Codetags Convention by Georg Maubach (RF17DA),
> <https://github.com/gmaubach/codetags-convention>, licensed under CC BY 4.0.

PEP 350, on which this convention is based, is in the public domain.
