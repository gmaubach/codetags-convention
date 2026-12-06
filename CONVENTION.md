Created: 2026-12-03 10.37\
Updated: 2026-12-06 10.33\
Tags: #programming #source #code #codetags #convention #comments #linting #pep350

# CONVENTION - Codetags - Parseable Editing Markers in Text and Code

## Fundamentals

| Item     | Value |
|--|--------|
| Version  | 1.0.0 |
| Status   | Released |
| Scope    | Source code, scripts, configuration files, Markdown, LaTeX and other text files |
| Basis    | PEP 350 "Codetags" (Micah Elliott, 2005), adapted |
| License  | CC BY 4.0 (this document), MIT (tools) |

### Purpose

Editing markers such as `TODO`, `FIXME` or "continue here" are used in nearly every
code base, but in many inconsistent spellings: `TODO:`, `%TODO%`, `__TODO__`,
`**TODO**`, `XXX`. These spellings collide with the syntax of the host format,
for example Markdown bold (`__x__`, `**x**`), Windows variables (`%x%`), YAML
directives (`%YAML`), Python dunder names (`__x__`) or SQL wildcards (`%`, `_`).
They cannot be found reliably and cannot be processed automatically.

This convention defines **codetags** that

1. are clearly distinguishable from ordinary comments,
2. never collide with the syntax of the host language,
3. can be parsed line by line into a database, like a structured log file,
4. **provoke an error** wherever possible if they are placed incorrectly, i.e.
   outside a comment.

### Background: PEP 350

PEP 350 proposed codetags for Python in 2005:

```
# MNEMONIC: Some (maybe multi-line) commentary. <field field ...>
```

The PEP was rejected only as a mandatory standard for the Python standard
library. Its catalogue of tags and fields is a sound basis and is adopted here
with the deviations listed in section 9. PEP 350 is in the public domain.

### Design principles

* **Readability before brevity.** A codetag is written once and read many times.
  Tag names and field keys are spelled out (`ASSIGNEE`, not `a:`).
* **Delimiter characters, as in structured logs.** Every element is introduced
  by its own character, so a line can be split without ambiguity.
* **Provoked errors.** Codetags are written in a form that is invalid code in
  most languages. A codetag that slips out of its comment breaks the build
  instead of silently changing the program or its data.

## Contents

### 1. Syntax

```
<comment> [TAG] !<AUTHOR>@<YYYY-MM-DD-HHMM> {KEY=value; KEY=value} $ <message>
<comment> + <continuation>
```

| Character | Element      | Required | Format |
|--|---|--|-------|
| `[ ]`     | Tag          | yes      | Upper-case letters `A-Z` from the tag list (section 3) |
| `!`       | Author       | yes      | Developer code, upper-case letters and digits `A-Z0-9` |
| `@`       | Created      | yes      | Local time `YYYY-MM-DD-HHMM` |
| `{ }`     | Fields       | no       | `KEY=value` pairs separated by `; ` (section 4) |
| `$`       | Message      | yes      | Free text up to the end of the line |
| `+`       | Continuation | no       | Further lines of the message |

* `<comment>` is the line-comment prefix of the host language (section 5).
* `<AUTHOR>` is a placeholder for the developer code of the person who writes
  the codetag. All examples in this document use the fictitious code `AB12CD`.
* Elements are separated by exactly **one** space.
* The pair `!<AUTHOR>@<YYYY-MM-DD-HHMM>` is the **key** of the codetag.

Minimal codetag:

```python
# [TODO] !AB12CD@2026-12-03-1405 $ Handle empty input files
```

Full codetag:

```python
# [TODO] !AB12CD@2026-12-03-1410 {ASSIGNEE=CD34EF; DUE=2026-12-31; PRIORITY=HIGH; TICKET=GH-42} $ Rework retry logic
```

### 2. Rules

**R1 - Comments only.** A codetag must be written inside a comment of the host
language. It must never stand as code, in a string literal, in a docstring or as
a data value. This is the central rule of the convention.

**R2 - Own line.** A codetag occupies its own comment line. It must not share a
line with code or data (no trailing comments such as `x = 1  # [TODO] ...`).

**R3 - Indentation.** A codetag is indented like the code it refers to.

**R4 - One space after the comment prefix.** Between the comment prefix and `[`
there is exactly one space: `# [TODO]`, `-- [TODO]`, `% [TODO]`.

**R5 - Unique key.** The key `!<AUTHOR>@<YYYY-MM-DD-HHMM>` is unique within a
repository. If an author writes several codetags in the same minute, the minute
is incremented by one for each further codetag. Exception: the two lines of a
block (R7) share the same key on purpose.

**R6 - Continuation lines.** A message that does not fit on one line continues
on directly following comment lines that start with `+ `. Any other line ends
the codetag. An ordinary comment directly below a codetag is therefore never
part of it.

**R7 - Blocks.** A codetag that refers to a range of lines is written twice,
with the same key and the field `BLOCK=BEGIN` or `BLOCK=END`. The two lines must
appear as a pair in the same file, `BEGIN` before `END`.

**R8 - Field syntax.** Keys are taken from the field list (section 4). Values
contain no spaces and none of the characters `;`, `=`, `{`, `}`. Lists inside a
value are separated by `,` (`ASSIGNEE=AB12CD,CD34EF`).

**R9 - Message.** The message starts after the first ` $ ` and runs to the end of
the line. It may contain any character, including `$`, `[`, `{` and `!`, except
the comment terminator of the host language (`-->`, `*/`; see section 5).

**R10 - Disjoint from log levels.** Tag names and field values must never be
equal to a log level name (section 7). This keeps codetags and log lines
separable even though both might use a similar layout.

**R11 - Completion.** A completed codetag is deleted. Its history is kept by
version control. Optionally, the line can be archived verbatim in a `DONE` file
at the root of the repository (see section 8.4).

**R12 - Time zone.** `Created` is local time without a time zone, like the time
stamps in file names. Teams working across time zones add `TZ=UTC` and write
the time in UTC.

### 3. Tags

| Tag           | PEP 350 origin   | Use for |
|---|---|--------|
| `TODO`        | `TODO`           | Pending task or feature |
| `CONTINUE`    | (new)            | Resume point: where work continues after a break |
| `FIXME`       | `FIXME` (`XXX`)  | Code that works badly, is unstable or needs refactoring |
| `BUG`         | `BUG`            | Known defect, usually tracked in a ticket system |
| `NOBUG`       | `NOBUG`          | Known problem that will deliberately not be fixed |
| `URGENT`      | `!!!` (`ALERT`)  | Needs immediate attention |
| `HACK`        | `HACK`           | Workaround or temporary solution |
| `PORT`        | `PORT`           | Code that depends on platform, version, country, data set or market segment |
| `CAVEAT`      | `CAVEAT`         | Non-obvious behaviour, pitfall |
| `QUESTION`    | `???`            | Something that is not understood |
| `NOTE`        | `NOTE`           | Point raised in a review that needs discussion |
| `IDEA`        | `IDEA`           | Possible enhancement, informal |
| `ENHANCEMENT` | `RFE`            | Planned enhancement ("request for enhancement") |
| `REQUIREMENT` | `REQ`            | Code that implements a specific formal requirement |
| `DOCUMENT`    | `TODOC`          | Code that still needs documentation |
| `REFERENCE`   | `SEE`            | Pointer to other code, documents or URLs |
| `GLOSSARY`    | `GLOSS`          | Definition of a project term |
| `FAQ`         | `FAQ`            | Spot that regularly needs explanation |
| `CREDIT`      | `CRED`           | Acknowledgement of external help or sources |
| `MATURITY`    | `STAT`           | File-level maturity indicator |
| `REVIEWED`    | `RVD`            | File-level indicator that a review took place |

Only the tags in this table are valid. PEP 350 synonyms such as `XXX`, `DEBUG`,
`BROKEN`, `WTF` or `RFE` are **not** used; the linter reports them and names the
tag to use instead.

### 4. Fields

| Key         | PEP 350 | Value | Example |
|---|--|-------|----|
| `ASSIGNEE`  | `a:`    | Developer code(s) of the person who is to do the work | `ASSIGNEE=CD34EF` |
| `DUE`       | `d:`    | `YYYY-MM-DD` | `DUE=2026-12-31` |
| `PRIORITY`  | `p:`    | `LOW`, `MEDIUM`, `HIGH`, `SHOWSTOPPER` | `PRIORITY=HIGH` |
| `TICKET`    | `t:`    | ID in an external tracker | `TICKET=GH-42` |
| `CATEGORY`  | `c:`    | Free category, upper case | `CATEGORY=DATA` |
| `STATUS`    | `s:`    | `UNEXPLORED`, `UNDERSTOOD`, `INPROGRESS`, `FIXED`, `CLOSED` | `STATUS=INPROGRESS` |
| `ITERATION` | `i:`    | Iteration or sprint number | `ITERATION=7` |
| `RELEASE`   | `r:`    | Target release | `RELEASE=2.1.0` |
| `BLOCK`     | (new)   | `BEGIN`, `END` (rule R7) | `BLOCK=BEGIN` |
| `TZ`        | (new)   | Time zone of `Created`, e.g. `UTC` (rule R12) | `TZ=UTC` |

Fields may appear in any order; the recommended order is the order of this
table. Teams may add their own keys if they are spelled-out English words in
upper case and do not collide with existing keys or log levels (section 7).

### 5. Embedding per language

| Host format | Comment prefix | Codetag line |
|----|---|--------|
| Python, R, Bash, PowerShell, Perl, Ruby | `#` | `# [TODO] !AB12CD@2026-12-03-1405 $ ...` |
| YAML, TOML, INI, Dockerfile, Makefile | `#` | `# [TODO] !AB12CD@2026-12-03-1405 $ ...` |
| SQL, Lua, Haskell, Ada | `--` | `-- [TODO] !AB12CD@2026-12-03-1405 $ ...` |
| C, C++, C#, Java, JavaScript, TypeScript, Go, Rust | `//` | `// [TODO] !AB12CD@2026-12-03-1405 $ ...` |
| LaTeX, Matlab, Octave | `%` | `% [TODO] !AB12CD@2026-12-03-1405 $ ...` |
| SPSS syntax | `*` ... `.` | `* [TODO] !AB12CD@2026-12-03-1405 $ ... .` |
| Markdown, HTML, XML | `<!--` ... `-->` | `<!-- [TODO] !AB12CD@2026-12-03-1405 $ ... -->` |

Language-specific notes:

* **Block comments** (`/* ... */`, `<!-- ... -->`): the codetag line ends with
  the comment terminator. Parsers strip it. The message must not contain the
  terminator, and in HTML/Markdown it must not contain `--`.
* **Markdown, HTML, XML:** codetags are only visible in the source, not in the
  rendered document. This is intended.
* **SPSS:** a `*` comment ends with a period at the end of the line. Each
  codetag line therefore ends with ` .`, which parsers strip.
* **LaTeX, Matlab:** write `% [TODO]`, never `%%`, because `%%` starts a cell in
  Matlab.
* **R:** use `#`, not `#'` (roxygen documentation).
* **Python:** use comments, not docstrings (rule R1).

### 6. Provoked errors

The characters `[`, `!` and `{` at the start of a line are invalid code in most
languages and reserved indicators in YAML. If a codetag is placed outside a
comment (violation of R1), the host language reports an error:

| Host format | Codetag outside a comment |
|---|------|
| Python | `SyntaxError` when the module is loaded |
| Bash with `set -euo pipefail` | Abort: `[TODO]: command not found` |
| Bash without `set -e` | Error message, **but the script continues** |
| YAML, as a line or as a value | `ScannerError` / `ParserError` |
| TOML | `TOMLDecodeError` |
| SQL (SQLite) | `OperationalError` (syntax error) |
| **INI** | **No error:** `[TODO]` silently becomes a section |
| **Markdown, LaTeX, plain text** | **No error:** the codetag appears as text |

Consequences:

* Bash scripts should start with `set -euo pipefail`.
* For INI, Markdown, LaTeX and plain text only the linter (section 8.1) detects
  a misplaced codetag. The linter is therefore part of the convention, not an
  optional extra.

(Results tested with Python 3, Bash, PyYAML, `tomllib`, `configparser` and
SQLite.)

### 7. Reserved names: log levels

Codetags and log lines share the delimiter idea (`[...]`, `@`, `$`). To keep
them apart, **tag names and field values must be disjoint from log level names.**
The following names are reserved and must never be used as a tag or a field
value:

| Source | Reserved names |
|--|-------|
| Python `logging` | `DEBUG`, `INFO`, `WARNING`, `WARN`, `ERROR`, `CRITICAL`, `FATAL`, `NOTSET` |
| syslog (RFC 5424) | `EMERG`, `EMERGENCY`, `ALERT`, `CRIT`, `ERR`, `NOTICE` |
| Java, Go, loguru and others | `TRACE`, `SEVERE`, `FINE`, `FINER`, `FINEST`, `CONFIG`, `VERBOSE`, `SUCCESS`, `PANIC` |

This is why this convention uses `URGENT` instead of PEP 350 `ALERT`, `CAVEAT`
instead of `WARNING`, excludes `DEBUG` as a synonym of `FIXME`, and uses
`SHOWSTOPPER` instead of `CRITICAL` as the highest priority.

**Procedure for extensions.** Whenever a tag, a field key, a field value or a
log level is added, in this convention or in a logging configuration:

1. Check the new name against the reserved list above and against the logging
   configurations in use.
2. Add new log levels to the reserved list.
3. Update the linter's list of tags and reserved names.
4. Increase the version of this convention (section 10).

### 8. Tools and processing

#### 8.1 Linter

The linter `codetag-lint` checks files and runs as a git pre-commit hook and in
continuous integration. It exits with a non-zero code if

1. a codetag stands outside a comment (R1) or shares a line with code (R2),
2. the tag is unknown, a PEP 350 synonym or a reserved name (sections 3, 7),
3. the author or the time stamp is malformed,
4. a key occurs twice (R5), except for block pairs,
5. `BLOCK=BEGIN` and `BLOCK=END` do not appear as a pair (R7),
6. a field key is unknown or a value is malformed (R8),
7. a continuation line `+` does not follow a codetag (R6),
8. the message is empty,
9. in release mode (`--release`): a `CONTINUE`, `FIXME`, `URGENT` or `BUG`
   codetag is still present.

The linter is described in its own document (see Reference).

#### 8.2 Editor snippet

A VS Code snippet inserts a codetag with the current time stamp; for example
`ct` + Tab gives `[TODO] !<AUTHOR>@2026-12-03-1405 $ ` and offers the tag list
as a choice. The author code is taken from a user setting. See Reference.

#### 8.3 Parsing and export

After the comment prefix and any comment terminator have been removed, a
codetag line matches this regular expression (Python, `re.VERBOSE`):

```
\[(?P<tag>[A-Z]+)\]
\ !(?P<author>[A-Z0-9]+)
@(?P<created>\d{4}-\d{2}-\d{2}-\d{4})
(?:\ \{(?P<fields>[A-Z]+=[^;={}\s]+(?:;\ [A-Z]+=[^;={}\s]+)*)\})?
\ \$\ (?P<message>.+)
```

A continuation line matches `^\+ (?P<text>.+)$` and is appended to the message
of the preceding codetag, separated by a space.

To find all codetags with `grep`:

```bash
grep -rnE '\[[A-Z]+\] ![A-Z0-9]+@[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{4}' .
```

Exported to a table, each codetag becomes one row:

| Column | Source |
|----|-----|
| `file`, `line`, `language` | Location of the codetag |
| `key` | `!<AUTHOR>@<created>` |
| `tag`, `author`, `created` | Required elements |
| `assignee`, `due`, `priority`, `ticket`, `category`, `status`, `iteration`, `release`, `block`, `tz` | Fields, empty if absent |
| `message` | Message including continuation lines |

An export tool to CSV and SQLite is described in its own document (see Reference).

#### 8.4 DONE file (optional)

Following PEP 350, completed codetags can be archived in a file `DONE` at the
root of the repository: the codetag line verbatim, without comment prefix,
followed by a line with the completion time stamp and an optional remark. An
empty line ends the entry.

```
[FIXME] !AB12CD@2026-12-03-1415 {TICKET=GH-42} $ Join returns duplicate rows
2026-12-05-0930 Fixed by adding the missing join key.

```

The `DONE` file is an archive, not source code; rule R1 does not apply to it.

### 9. Deviations from PEP 350

| PEP 350 | This convention | Reason |
|-----|-----|----|
| `# MNEMONIC: text <fields>` | `# [TAG] !AUTHOR@TIME {fields} $ text` | Delimiter per element, parseable like a log line, provokes errors outside comments |
| Fields optional, author as bare initials | Author and creation time required | Every codetag needs an owner and a unique key |
| One-letter field prefixes (`a:`, `d:`, `p:` ...) | Spelled-out keys (`ASSIGNEE`, `DUE`, `PRIORITY` ...) | Readability; no need to memorise abbreviations |
| Priority `p:0` to `p:3` | `LOW`, `MEDIUM`, `HIGH`, `SHOWSTOPPER` | Readability; `CRITICAL` is a log level |
| Many synonyms per tag | Exactly one name per tag | Unambiguous search and parsing |
| `!!!` / `ALERT` | `URGENT` | `ALERT` is a syslog level |
| `???` | `QUESTION` | Readability; `?` is a glob/regex character |
| `RFE`, `REQ`, `TODOC`, `SEE`, `GLOSS`, `CRED` | `ENHANCEMENT`, `REQUIREMENT`, `DOCUMENT`, `REFERENCE`, `GLOSSARY`, `CREDIT` | Spelled out |
| `STAT` | `MATURITY` | `STATUS` is already a field key |
| `DEBUG` as synonym of `FIXME` | Excluded | `DEBUG` is a log level |
| No resume marker | `CONTINUE` | Marks where work continues after a break |
| No blocks | `BLOCK=BEGIN` / `BLOCK=END` | Marks ranges such as platform- or data-dependent code |
| Multi-line text ends with `<...>` | Continuation lines start with `+` | Unambiguous end without a closing element |

### 10. Versioning

The convention uses semantic versioning:

* **Major:** incompatible change of the syntax or removal of a tag or field.
* **Minor:** new tag, new field key or new field value.
* **Patch:** clarifications without effect on valid codetags.

### 11. Examples

#### 11.1 Python

```python
# == [ CONVENTIONS ] ===================================
# Codetags: CONVENTION - Codetags 1.0.0
# <comment> [TAG] !<AUTHOR>@<YYYY-MM-DD-HHMM> {KEY=value} $ message

import csv


def read_rows(path: str) -> list[dict]:
    # [CONTINUE] !AB12CD@2026-12-03-1405 $ Add encoding detection, then tests
    with open(path, newline="", encoding="utf-8") as handle:
        # [CAVEAT] !AB12CD@2026-12-03-1406 $ DictReader treats the first row
        # + as header even if the file has none.
        return list(csv.DictReader(handle))


def retry(call, attempts: int = 3):
    # [TODO] !AB12CD@2026-12-03-1410 {ASSIGNEE=CD34EF; DUE=2026-12-31; PRIORITY=HIGH} $ Add backoff
    for _ in range(attempts):
        try:
            return call()
        # [HACK] !AB12CD@2026-12-03-1411 {TICKET=GH-17} $ Too broad, narrow down
        except Exception:
            pass
```

The comment `# + as header even if ...` continues the `CAVEAT` (rule R6).

#### 11.2 Bash

```bash
#!/usr/bin/env bash
set -euo pipefail

# [PORT] !AB12CD@2026-12-03-1420 {CATEGORY=OS; BLOCK=BEGIN} $ GNU vs. BSD sed
if sed --version >/dev/null 2>&1; then
    SED_INPLACE=(sed -i)
else
    SED_INPLACE=(sed -i '')
fi
# [PORT] !AB12CD@2026-12-03-1420 {CATEGORY=OS; BLOCK=END} $ GNU vs. BSD sed

# [URGENT] !AB12CD@2026-12-03-1421 {PRIORITY=SHOWSTOPPER} $ Path is not quoted
rm -rf $TARGET_DIR/cache
```

#### 11.3 SQL

```sql
-- [FIXME] !AB12CD@2026-12-03-1430 {TICKET=GH-42; STATUS=UNDERSTOOD} $ Join returns duplicates
SELECT o.id, c.name
FROM orders o
JOIN customers c ON c.region = o.region;

-- [REQUIREMENT] !AB12CD@2026-12-03-1431 {TICKET=REQ-7} $ Only active customers
SELECT * FROM customers WHERE active = 1;
```

#### 11.4 YAML

```yaml
# [QUESTION] !AB12CD@2026-12-03-1440 $ Is 30 s enough for the slow mirror?
timeout: 30
mirrors:
  # [TODO] !AB12CD@2026-12-03-1441 {RELEASE=2.1.0} $ Add the EU mirror
  - https://mirror.example.org
```

Wrong, violates R2 (trailing comment):

```yaml
timeout: 30  # [QUESTION] !AB12CD@2026-12-03-1440 $ Enough?
```

#### 11.5 Markdown

```markdown
## Results

<!-- [CONTINUE] !AB12CD@2026-12-03-1450 $ Write the interpretation of table 3 -->
<!-- [REFERENCE] !AB12CD@2026-12-03-1451 $ Data source: see methods section -->

Table 3 shows ...
```

#### 11.6 LaTeX

```latex
\section{Method}
% [TODO] !AB12CD@2026-12-03-1500 {DUE=2026-12-10} $ Cite the original paper
% [GLOSSARY] !AB12CD@2026-12-03-1501 $ Panel: repeated survey of the same people
We use a panel design.
```

#### 11.7 SPSS syntax

```
* [PORT] !AB12CD@2026-12-03-1510 {CATEGORY=COUNTRY; BLOCK=BEGIN} $ DE only .
RECODE region (1 THRU 16 = 1) (ELSE = 0) INTO region_de.
* [PORT] !AB12CD@2026-12-03-1510 {CATEGORY=COUNTRY; BLOCK=END} $ DE only .
EXECUTE.
```

#### 11.8 JavaScript

```javascript
// [ENHANCEMENT] !AB12CD@2026-12-03-1520 {ITERATION=8} $ Support dark mode
function applyTheme(theme) {
  // [IDEA] !AB12CD@2026-12-03-1521 $ Read the system preference
  document.body.dataset.theme = theme;
}
```

#### 11.9 File-level tags

```python
# [MATURITY] !AB12CD@2026-12-03-1530 {STATUS=INPROGRESS} $ Beta, API may change
# [REVIEWED] !CD34EF@2026-12-04-0900 $ Code review of version 0.3 done
# [CREDIT] !AB12CD@2026-12-03-1531 $ Parsing approach based on PEP 350
```

#### 11.10 Time zone

```python
# [TODO] !AB12CD@2026-12-03-0905 {TZ=UTC} $ Align with the team in another zone
```

#### 11.11 Wrong: codetag outside a comment

```python
x = 1
[TODO] !AB12CD@2026-12-03-1405 $ Handle empty input
```

Python stops with `SyntaxError` when loading the module. In a Markdown or INI
file the same mistake causes no error, so only the linter finds it.

#### 11.12 Wrong: common mistakes and corrections

| Wrong | Problem | Correct |
|-----|---|-----|
| `# TODO: fix this` | Not a codetag, not parseable | `# [TODO] !AB12CD@2026-12-03-1405 $ Fix this` |
| `# [XXX] !AB12CD@...` | PEP 350 synonym | `# [FIXME] !AB12CD@...` |
| `# [WARNING] !AB12CD@...` | Reserved log level | `# [CAVEAT] !AB12CD@...` |
| `# [TODO] !ab12cd@...` | Author not upper case | `# [TODO] !AB12CD@...` |
| `# [TODO] !AB12CD@2026-12-03 14:05 ...` | Wrong time stamp format | `# [TODO] !AB12CD@2026-12-03-1405 ...` |
| `# [TODO] !AB12CD@... {PRIORITY=CRITICAL} ...` | Reserved value | `{PRIORITY=SHOWSTOPPER}` |
| `# [TODO] !AB12CD@... {DUE = 2026-12-31} ...` | Spaces in field | `{DUE=2026-12-31}` |
| `# [TODO] !AB12CD@... Fix this` | `$` missing | `# [TODO] !AB12CD@... $ Fix this` |
| `#[TODO] !AB12CD@...` | No space after prefix (R4) | `# [TODO] !AB12CD@...` |

## Reference

* PEP 350 - Codetags: <https://peps.python.org/pep-0350/> (public domain)
* RFC 5424 - The Syslog Protocol, section 6.2.1 (severity levels):
  <https://www.rfc-editor.org/rfc/rfc5424>
* Python `logging` levels: <https://docs.python.org/3/library/logging.html#logging-levels>
* Semantic Versioning 2.0.0: <https://semver.org/>
* Tool documents of this convention (planned, part of the repository):
  * `tools/codetag-lint/README.md` - TOOL - Codetags - Linter and pre-commit hook
  * `tools/vscode/README.md` - TOOL - Codetags - VS Code snippets
  * `tools/codetag-export/README.md` - TOOL - Codetags - Export to CSV and SQLite

**./.**
