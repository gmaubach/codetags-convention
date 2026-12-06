---
name: Tag or field proposal
about: Propose a new tag, field key or field value for the Codetags Convention
title: "[Proposal] "
labels: proposal
---

## Proposal

<!-- Which name do you propose, and is it a tag, a field key or a field value? -->

* Kind: tag / field key / field value
* Name:

## Use case

<!-- Describe at least one real situation that existing tags or fields do not cover. -->

## Example codetag

```
# [TAG] !AB12CD@2026-12-03-1405 {KEY=value} $ message
```

## Checklist (section 7 of CONVENTION.md)

- [ ] The name is not a reserved log level name (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`, `ALERT`, `NOTICE`, `TRACE` ... see section 7).
- [ ] The name is not a log level in any logging framework I know of (if it is, name the framework below).
- [ ] The name does not duplicate the meaning of an existing tag or field.
- [ ] The name is a spelled-out English word in upper case (`A-Z` only), not an abbreviation.

## Log levels to add to the reserved list (optional)

<!-- If you know of log levels missing from section 7, list them with their source. -->
