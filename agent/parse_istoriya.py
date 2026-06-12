#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Парсер теста по истории из извлечённого текста PDF в JSON-схему тренажёра.
Используется ОДНОКРАТНО для подготовки данных пилотного предмета.
В самом веб-приложении Python не используется (только JS/HTML).

Заполняет: id, topic, question, context, options.
НЕ заполняет: answer (=null), explanation (=null) — это работа ИИ-агента (см. agent/TZ_AGENT.md).
"""
import json
import re
import sys
from pathlib import Path

SRC = Path("docs/extracted/istoriya_test.txt")
OUT = Path("src/data/istoriya.json")

# Темы (по диапазонам номеров вопросов теста)
TOPICS = [
    {"id": "vov",          "title": "Великая Отечественная война (1941–1945)", "range": (1, 21)},
    {"id": "late_stalin",  "title": "СССР в 1945–1953 гг. Поздний сталинизм",  "range": (22, 29)},
    {"id": "ottepel",      "title": "«Оттепель». СССР при Н.С. Хрущёве",       "range": (30, 50)},
    {"id": "perestroika",  "title": "Перестройка (1985–1991)",                 "range": (51, 65)},
    {"id": "modern",       "title": "Россия в конце XX – начале XXI в.",       "range": (66, 70)},
]

def topic_for(num):
    for t in TOPICS:
        lo, hi = t["range"]
        if lo <= num <= hi:
            return t["id"]
    return "other"

# Метки вариантов: а) б) в) г) (рус) и латинские A) Б) В) Г) встречаются вперемешку
OPT_RE = re.compile(r'^[\s]*([абвгАБВГAaBbГгCcDd])\)\s*(.*)$')
Q_RE = re.compile(r'^[\s]*(\d{1,2})\.\s*(.*)$')

def normalize_opt_marker(m):
    return m.lower()

def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    # отрезаем cat -n префиксы не нужны — читаем сырой файл
    questions = []
    cur = None
    # state: collecting question stem / options
    mode = None  # 'stem' or 'options'
    pending_opt = None

    def flush_opt():
        nonlocal pending_opt
        if cur is not None and pending_opt is not None:
            cur["options"].append(pending_opt.strip())
            pending_opt = None

    def flush_q():
        nonlocal cur
        if cur is not None:
            flush_opt()
            questions.append(cur)
            cur = None

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            continue
        # пропускаем заголовок
        if "Тест для подготовки" in line:
            continue

        mq = Q_RE.match(line)
        mo = OPT_RE.match(line)

        # Новая нумерованная строка-вопрос. Но "1)" внутри вариантов исключаем —
        # тут вопросы нумеруются "N." а варианты "X)". Q_RE требует точку.
        if mq and (cur is None or len(cur["options"]) >= 2):
            flush_q()
            num = int(mq.group(1))
            cur = {
                "id": f"ist-{num:03d}",
                "num": num,
                "topic": topic_for(num),
                "question": mq.group(2).strip(),
                "context": None,
                "options": [],
                "answer": None,
                "explanation": None,
                "needs_review": False,
            }
            mode = "stem"
            continue

        if cur is None:
            continue

        if mo:
            flush_opt()
            pending_opt = mo.group(2)
            mode = "options"
            continue

        # продолжение
        if mode == "options" and pending_opt is not None:
            pending_opt += " " + line.strip()
        elif mode == "stem":
            # многострочный вопрос или вставленный документ-отрывок
            txt = line.strip()
            # эвристика: длинные «документные» куски пойдут как продолжение вопроса
            cur["question"] += " " + txt
        # игнор прочего

    flush_q()

    # чистка: схлопываем двойные пробелы
    for q in questions:
        q["question"] = re.sub(r'\s+', ' ', q["question"]).strip()
        q["options"] = [re.sub(r'\s+', ' ', o).strip() for o in q["options"]]
        del q["num"]

    data = {
        "subject_id": "istoriya",
        "subject": "История",
        "icon": "📜",
        "source": "docs/22_история_тест.pdf",
        "topics": [{"id": t["id"], "title": t["title"]} for t in TOPICS],
        "questions": questions,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # отчёт
    bad = [q["id"] for q in questions if len(q["options"]) != 4]
    print(f"Вопросов: {len(questions)}")
    print(f"С числом вариантов != 4: {bad}")

if __name__ == "__main__":
    main()
