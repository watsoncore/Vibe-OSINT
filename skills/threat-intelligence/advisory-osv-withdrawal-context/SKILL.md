---
name: advisory-osv-withdrawal-context
description: Determine if an OSV record is withdrawn and what that means for case
  evidence.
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

Determine if an OSV record is withdrawn and what that means for case evidence.

## Когда запускать

Scope the request to this question about a public subject. Determine if an OSV record is withdrawn and what that means for case evidence.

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

1. Read withdrawn and modified time, then inspect reference advisory explanation.
2. Apply this acceptance test. Treat withdrawal as dated source status instead of erasing prior observation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat withdrawal as dated source status instead of erasing prior observation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check successor advisory or corrected alias if provided.

## Проверка совпадений

Treat withdrawal as dated source status instead of erasing prior observation.

## Ошибки и ограничения

A withdrawal can reflect a duplicate, not its technical resolution.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "CVE-2021-44228"}
```

```json
{"evidence": [], "limitations": ["A withdrawal can reflect a duplicate, not its technical resolution."]}
```
