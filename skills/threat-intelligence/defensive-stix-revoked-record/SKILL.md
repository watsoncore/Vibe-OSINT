---
name: defensive-stix-revoked-record
description: Determine whether a public STIX record is current or revoked.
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

Determine whether a public STIX record is current or revoked.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a public STIX record is current or revoked.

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

1. Open exact STIX ID and compare modified and revoked among versions in the repository.
2. Apply this acceptance test. Keep revoked distinct from deleted and relate source versions by ID.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep revoked distinct from deleted and relate source versions by ID. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the new/replacement object if linked officially.

## Проверка совпадений

Keep revoked distinct from deleted and relate source versions by ID.

## Ошибки и ограничения

Bundles can contain old revoked observations for audit.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official MITRE ATT&CK STIX release and the object ID recorded in it"}
```

```json
{"evidence": [], "limitations": ["Bundles can contain old revoked observations for audit."]}
```
