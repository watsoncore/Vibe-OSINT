---
name: advisory-osv-alias-normalization
description: Join public OSV and CVE advisory records without double-counting an issue.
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

Join public OSV and CVE advisory records without double-counting an issue.

## Когда запускать

Scope the request to this question about a public subject. Join public OSV and CVE advisory records without double-counting an issue.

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

1. Fetch OSV exact ID and inspect aliases versus related identifiers.
2. Apply this acceptance test. Only alias IDs mark equivalent advisory identity; preserve ecosystem-specific affected data.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Only alias IDs mark equivalent advisory identity; preserve ecosystem-specific affected data. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read maintainer advisory for the actual patch boundary.

## Проверка совпадений

Only alias IDs mark equivalent advisory identity; preserve ecosystem-specific affected data.

## Ошибки и ограничения

Related IDs can describe different vulnerabilities.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "CVE-2021-44228"}
```

```json
{"evidence": [], "limitations": ["Related IDs can describe different vulnerabilities."]}
```
