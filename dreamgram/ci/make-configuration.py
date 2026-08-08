#!/usr/bin/env python3
"""Готовит конфигурацию сборки DreamGram.

Печатает в stdout путь к конфигурации, которую надо скормить Make.py.

Подставные профили из build-system/fake-codesigning жёстко привязаны к
C67CF9S4VU.ph.telegra.Telegraph, поэтому bundle_id и team_id остаются
телеграмовскими — иначе сборка падает на codesign. Свой bundle id
проставляется позже, при переподписи на стороне пользователя.

Из своего подставляем только api_id / api_hash, и только из переменных
окружения. В репозиторий они не попадают никогда.
"""

import json
import os
import sys

STOCK = "build-system/appstore-configuration.json"
TARGET_DIR = "build-input"
# Путь печатается в stdout и уходит в Make.py, поэтому всегда с прямым слэшем:
# сборка идёт на macOS, а генерировать конфиг иногда удобно и на Windows.
TARGET = TARGET_DIR + "/dreamgram-configuration.json"


def main() -> int:
    api_id = os.environ.get("DG_API_ID", "").strip()
    api_hash = os.environ.get("DG_API_HASH", "").strip()

    if not api_id or not api_hash:
        # Секретов нет — отдаём стоковую конфигурацию. Собрать её можно,
        # но входить в аккаунт таким артефактом нельзя: в нём чужой api_id.
        print(STOCK)
        return 0

    with open(STOCK, encoding="utf-8") as f:
        config = json.load(f)

    config["api_id"] = api_id
    config["api_hash"] = api_hash

    os.makedirs(TARGET_DIR, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

    print(TARGET)
    return 0


if __name__ == "__main__":
    sys.exit(main())
