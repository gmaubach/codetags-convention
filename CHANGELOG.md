# Changelog

All notable changes to the Codetags Convention are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the convention follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

* Commit message convention (types, scopes, AI assistance) in
  `CONTRIBUTING.md`
* DOI badge in `README.md` (Zenodo concept DOI, resolves to the latest
  version)

## [1.0.0] - 2026-12-07

First public version.

### Added

* Syntax: `<comment> [TAG] !<AUTHOR>@<YYYY-MM-DD-HHMM> {KEY=value} $ message`
* 20 tags based on PEP 350, plus `CONTINUE` for resume points
* Spelled-out field keys (`ASSIGNEE`, `DUE`, `PRIORITY` ...)
* Tag names and values are disjoint from common log levels
* Embedding rules for Python, Bash, SQL, YAML, Markdown, LaTeX, SPSS,
  JavaScript and more
* Tested behaviour when a codetag is placed outside a comment
* Examples of valid and invalid codetags
* `CITATION.cff` with citation metadata for GitHub and Zenodo

[Unreleased]: https://github.com/gmaubach/codetags-convention/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/gmaubach/codetags-convention/releases/tag/v1.0.0
