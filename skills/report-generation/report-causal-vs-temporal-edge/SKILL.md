---
name: report-causal-vs-temporal-edge
description: Check whether a graph edge shows timing or an established causal claim.
version: 1.0.0
category: report-generation
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - llm
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check whether a graph edge shows timing or an established causal claim.

## Когда запускать

Scope the request to this question about a public subject. Check whether a graph edge shows timing or an established causal claim.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Read the source for each proposed cause and attach experimental, documentary or institutional evidence if present.
2. Apply this acceptance test. Represent sequence as before/after until causation has separate evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Represent sequence as before/after until causation has separate evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Add a plausible alternate explanation and test with another source.

## Проверка совпадений

Represent sequence as before/after until causation has separate evidence.

## Ошибки и ограничения

Temporal adjacency alone is an observational relationship.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Temporal adjacency alone is an observational relationship."]}
```
