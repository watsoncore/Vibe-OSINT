---
name: defensive-stix-relation-evidence
description: Validate a public STIX relationship's source and target.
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

Validate a public STIX relationship's source and target.

## Когда запускать

Scope the request to this question about a public subject. Validate a public STIX relationship's source and target.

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

1. Compare source_ref, target_ref, relationship_type and external references in the supplied bundle.
2. Apply this acceptance test. Require both objects and cite relationship provenance independently of display names.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require both objects and cite relationship provenance independently of display names. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check referenced original publication for evidence statement.

## Проверка совпадений

Require both objects and cite relationship provenance independently of display names.

## Ошибки и ограничения

Objects can appear in separate bundles.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official MITRE ATT&CK STIX release and the object ID recorded in it"}
```

```json
{"evidence": [], "limitations": ["Objects can appear in separate bundles."]}
```
