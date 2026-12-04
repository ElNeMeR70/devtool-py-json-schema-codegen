# devtool-py-json-schema-codegen — JSON to Pydantic, TypeScript, Zod & Go Struct Generator

> Zero-dependency CLI & library that infers strict Pydantic v2 models, TypeScript interfaces, Zod schemas, and Go structs from raw JSON payloads.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Zero-dependency CLI & library that infers strict Pydantic v2 models, TypeScript interfaces, Zod schemas, and Go structs from raw JSON payloads.

**AR (محول JSON الفوري إلى نماذج Pydantic و TypeScript و Zod و Go):** أداة ومكتبة فائقة السرعة بدون اعتماديات خارجية لتحويل ملفات JSON تلقائياً إلى نماذج Pydantic v2 وواجهات TypeScript ومخططات Zod وهياكل Go.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-json-schema-codegen.git
cd devtool-py-json-schema-codegen
python core.py '{"id": 101, "username": "mahmoud", "pro": true}' --target typescript
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-json-schema-codegen)
