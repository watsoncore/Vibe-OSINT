---
name: defensive-sample-label-disagreement
description: Describe inconsistent public detections for one known hash.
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

Describe inconsistent public detections for one known hash.

## Когда запускать

Scope the request to this question about a public subject. Describe inconsistent public detections for one known hash.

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

1. Compare publicly available report dates and family label conventions at the same SHA-256.
2. Apply this acceptance test. Record provider assertions, scan dates and denominator; avoid majority-vote certainty.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record provider assertions, scan dates and denominator; avoid majority-vote certainty. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Consult an official vendor report describing the sample hash.

## Проверка совпадений

Record provider assertions, scan dates and denominator; avoid majority-vote certainty.

## Ошибки и ограничения

Family labels can differ without describing different bytes.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A SHA-256 from an approved internal incident record, used for public metadata correlation"}
```

```json
{"evidence": [], "limitations": ["Family labels can differ without describing different bytes."]}
```
