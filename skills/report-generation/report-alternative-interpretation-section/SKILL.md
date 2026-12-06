---
name: report-alternative-interpretation-section
description: Include plausible alternatives when a conclusion rests on weak evidence.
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

Include plausible alternatives when a conclusion rests on weak evidence.

## Когда запускать

Scope the request to this question about a public subject. Include plausible alternatives when a conclusion rests on weak evidence.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. List evidence that supports each interpretation and a public disambiguating observation.
2. Apply this acceptance test. Keep earlier confidence unchanged until further evidence passes a declared test.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep earlier confidence unchanged until further evidence passes a declared test. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use independent data with different observational biases.

## Проверка совпадений

Keep earlier confidence unchanged until further evidence passes a declared test.

## Ошибки и ограничения

Several hypotheses can remain consistent with a limited dataset.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Several hypotheses can remain consistent with a limited dataset."]}
```
