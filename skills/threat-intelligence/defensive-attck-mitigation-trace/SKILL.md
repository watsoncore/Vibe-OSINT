---
name: defensive-attck-mitigation-trace
description: Trace a documented MITRE mitigation to its source reference.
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

Trace a documented MITRE mitigation to its source reference.

## Когда запускать

Scope the request to this question about a public subject. Trace a documented MITRE mitigation to its source reference.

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

1. Read mitigation record and official technique relationships for the supplied documentation ID.
2. Apply this acceptance test. Match relationship and cite the source definition rather than inferring control effectiveness.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match relationship and cite the source definition rather than inferring control effectiveness. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review vendor remediation docs for actual implementation choices.

## Проверка совпадений

Match relationship and cite the source definition rather than inferring control effectiveness.

## Ошибки и ограничения

A mapping provides taxonomy context rather than proof of protection.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "MITRE ATT&CK technique T1059 in two officially published Enterprise bundles"}
```

```json
{"evidence": [], "limitations": ["A mapping provides taxonomy context rather than proof of protection."]}
```
