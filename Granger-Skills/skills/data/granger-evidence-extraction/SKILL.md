---
name: granger-evidence-extraction
description: Выделить проверяемые наблюдения из CSV, JSON, HTML, TXT и отчётов с сохранением точного указателя.
version: 1.1.0
category: data
implementation: methodological
requires:
  providers: []
  tools: []
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Evidence Extraction
  triggers: извлечение аудируемых доказательств
---

## Вход

Запишите хеш файла и кодировку. Выберите указатель: row key, JSON Pointer, страница и подпись, DOM locator или диапазон строк.

## Проверка

Сохрани хеш, кодировку и точный локатор CSV, JSON Pointer, DOM, строки или страницу. Извлеки факт с заголовком, единицей и исходным фрагментом; проверь OCR по оригиналу.

## Вычисления и источники

Индекс, агрегаты и проверки ключей исполняй в Python/SQLite или подходящем вычислительном инструменте. [Справка](https://www.w3.org/TR/prov-dm/).

## Вывод

Вывод должен заново извлекаться по локатору. Цитату внутри документа не приписывай его автору без контекста. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
