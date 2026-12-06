---
name: defensive-attck-technique-deprecation
description: Verify that a published ATT&CK technique reference is current.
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

Verify that a published ATT&CK technique reference is current.

## Когда запускать

Scope the request to this question about a public subject. Verify that a published ATT&CK technique reference is current.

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

1. Look up exact T identifier in MITRE's public catalog and inspect version and deprecation state.
2. Apply this acceptance test. Distinguish parent technique, subtechnique and deprecated mapping; record matrix context.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish parent technique, subtechnique and deprecated mapping; record matrix context. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open replacement entries for an updated defensive taxonomy mapping.

## Проверка совпадений

Distinguish parent technique, subtechnique and deprecated mapping; record matrix context.

## Ошибки и ограничения

IDs and modified text can change across releases.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "MITRE ATT&CK technique T1059 in two officially published Enterprise bundles"}
```

```json
{"evidence": [], "limitations": ["IDs and modified text can change across releases."]}
```
