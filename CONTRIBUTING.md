# Contributing

Thank you for your interest in the Codetags Convention. Feedback, questions and
proposals are welcome as GitHub issues.

## Reporting a problem

Open an issue and describe

* the section of [CONVENTION.md](CONVENTION.md) concerned,
* what is unclear, wrong or missing,
* if possible, a codetag line that shows the problem.

## Proposing a new tag, field key or field value

Use the issue template **Tag or field proposal**. Every proposal goes through
the extension procedure of section 7 of the convention:

1. **Log level check.** The new name must not equal a reserved log level name
   (section 7) or a log level of a widely used logging framework. If you know
   of a log level that is missing from the reserved list, please report it.
2. **No synonyms.** The new name must not duplicate the meaning of an existing
   tag or field. The convention has exactly one name per meaning.
3. **Spelled out.** Tag names and field keys are English words in upper case
   (`A-Z` only), not abbreviations.
4. **Use case.** Describe at least one real situation that existing tags or
   fields do not cover.

Accepted proposals increase the version (section 10):

| Change | Version |
|--------|---------|
| Clarification without effect on valid codetags | Patch |
| New tag, field key or field value | Minor |
| Incompatible syntax change, removal of a tag or field | Major |

## Pull requests

Small corrections (typos, broken links, clearer wording) can be sent directly
as pull requests. For changes to the syntax, tags or fields, please open an
issue first.

## Commit messages

The subject line of a commit follows the pattern

```text
TYPE (SCOPE): short summary
```

* **TYPE** in upper case, followed by one space before the parenthesis:

  | Type | Meaning |
  |------|---------|
  | `FEAT` | New tag, field key or field value |
  | `FIX` | Correction of a rule or an example |
  | `DOCS` | Documentation only, no effect on valid codetags |
  | `STYLE` | Formatting only |
  | `REFACTOR` | Restructuring without change of meaning |
  | `CHORE` | Maintenance, repository setup |

* **SCOPE** is one of:

  | Scope | Files |
  |-------|-------|
  | `CONV` | Rules in [CONVENTION.md](CONVENTION.md) |
  | `EXAMPLES` | Examples in `examples/` |
  | `META` | `CITATION.cff`, `CHANGELOG.md`, `LICENSE`, `README.md` |
  | `CONTRIB` | `CONTRIBUTING.md` and `.github/` |

* **Summary** in imperative mood, at most about 72 characters, no full stop.

Example: `DOCS (META): Add CITATION.cff for citation and Zenodo DOI`

### AI assistance

If a commit was written with the help of an AI tool, say so in the trailer
and confirm that a human has checked it:

```text
Co-Authored-By: <AI tool and model> <address of the tool>
Human-verified-by: <your name> <your address>
```

## License of contributions

Contributions to documents are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), contributions to
tools under the MIT License, as described in the [README](README.md).
