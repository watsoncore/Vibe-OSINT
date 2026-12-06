---
name: public-incident-record-vs-person
description: Separate a publicly reported breach record count from a claim about unique
  individuals.
version: 1.0.0
category: threat-intelligence
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - osv
  - cisa-kev
  - nvd
  - hibp
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Separate a publicly reported breach record count from a claim about unique individuals.

## Когда запускать

Scope the request to this question about a public subject. Separate a publicly reported breach record count from a claim about unique individuals.

## Входные данные

`subject` is a supplied public advisory ID, release package identity or official incident notice. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `osv`, `cisa-kev`, `nvd`, `hibp`.

- [Primary documentation 1](https://github.com/ossf/osv-schema)
- [Primary documentation 2](https://nvd.nist.gov/developers/vulnerabilities)
- [Primary documentation 3](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Primary documentation 4](https://haveibeenpwned.com/API/v3)
- [Primary documentation 5](https://github.com/mitre/cti)

## Порядок исследования

1. Read official incident notice and metadata definitions for records, accounts and people.
2. Apply this acceptance test. Quote the published unit and uncertainty interval instead of converting counts automatically.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Quote the published unit and uncertainty interval instead of converting counts automatically. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow supplemental notices if the reporting population is updated.

## Проверка совпадений

Quote the published unit and uncertainty interval instead of converting counts automatically.

## Ошибки и ограничения

Repeated or incomplete records can inflate counts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public vendor advisory URL and the publisher's date for the same incident"}
```

```json
{"evidence": [], "limitations": ["Repeated or incomplete records can inflate counts."]}
```
