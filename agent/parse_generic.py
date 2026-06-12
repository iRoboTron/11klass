#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Универсальный парсер тестов (извлечённый текст PDF) → JSON-структура тренажёра.
Заполняет id/topic/question/options. answer=null, explanation=null — это работа
контент-агента (отдельный шаг apply_content_<id>.py).

Поддерживает форматы меток вариантов:
  а) б) в) г)      |  А) Б) В) Г)
  a) b) c) d)      |  А. Б. В. Г.
  (a) (b) (c) (d)  |  1) 2) 3) 4)   (математика)
Вопросы: "N." в начале строки  ИЛИ  "Вопрос N:".

Запуск:
  python3 agent/parse_generic.py <id> <source.txt>
Конфигурация предметов (название/иконка/темы) — в SUBJECTS ниже.
"""
import json
import re
import sys
from pathlib import Path

# id -> (Название, иконка, [(topic_id, Заголовок, lo, hi)])
SUBJECTS = {
  "obshchestvoznanie": ("Обществознание", "⚖️", None),
  "russkiy": ("Русский язык", "✍️", None),
  "literatura": ("Литература", "📖", None),
  "angliyskiy": ("Английский язык", "🇬🇧", None),
  "geografiya": ("География", "🌍", None),
  "biologiya": ("Биология", "🧬", None),
  "fizkultura": ("Физкультура", "🏅", None),
  "informatika": ("Информатика", "💻", None),
  "algebra": ("Алгебра", "➗", None),
  "geometriya": ("Геометрия", "📐", None),
  "fizika": ("Физика", "⚛️", None),
  "himiya": ("Химия", "🧪", None),
  "veroyatnost_statistika": ("Вероятность и статистика", "🎲", None),
}

PREFIX = {
  "obshchestvoznanie": "obsh", "russkiy": "rus", "literatura": "lit",
  "angliyskiy": "eng", "geografiya": "geo", "biologiya": "bio",
  "fizkultura": "fiz", "informatika": "inf", "algebra": "alg",
  "geometriya": "geom", "fizika": "phys", "himiya": "him",
  "veroyatnost_statistika": "ver",
}

Q_NUM = re.compile(r'^\s*(\d{1,3})\.\s*(.*)$')
Q_WORD = re.compile(r'^\s*Вопрос\s*(\d+)\s*:?\s*(.*)$', re.IGNORECASE)
# буквенная метка: а)/A./(b)/Б./- А)  — допускаем ведущий дефис/буллет, ")" или "."
OPT_LETTER = re.compile(r'^\s*[-–—•*]?\s*\(?\s*([абвгдеёa-fА-ЕA-F])\s*[\).]\s+(.+?)\s*$')
# числовая метка варианта — ТОЛЬКО ")" (чтобы не путать с нумерацией вопросов "N.")
OPT_NUM = re.compile(r'^\s*[-–—•*]?\s*\(?\s*([1-9])\s*\)\s+(.+?)\s*$')

def parse(subject_id, src_path):
    name, icon, _ = SUBJECTS[subject_id]
    pref = PREFIX[subject_id]
    lines = Path(src_path).read_text(encoding="utf-8").splitlines()

    questions = []
    cur = None
    pending = None  # текущий собираемый вариант
    mode = None

    def flush_opt():
        nonlocal pending
        if cur is not None and pending is not None:
            cur["options"].append(re.sub(r'\s+', ' ', pending).strip())
            pending = None

    def flush_q():
        nonlocal cur
        if cur is not None:
            flush_opt()
            if cur["question"] and len(cur["options"]) >= 2:
                questions.append(cur)
            cur = None

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            continue
        s = line.strip()
        # заголовки-мусор
        if re.match(r'^\d+\s*класс', s, re.IGNORECASE) or s.lower().startswith("тест для подготовки"):
            continue

        mqn = Q_NUM.match(line)
        mqw = Q_WORD.match(line)
        mol = OPT_LETTER.match(line)
        mon = OPT_NUM.match(line)
        mo = mol or mon

        # числовая метка-вариант (математика) трактуется как вариант, только если открыт вопрос
        is_numeric_opt = bool(mon and cur is not None)

        # начало нового вопроса
        start_q = False
        qtext = None
        if mqw:
            start_q, qtext = True, mqw.group(2).strip()
        elif mqn and not (is_numeric_opt and cur is not None):
            # "N." — вопрос, если ещё нет текущего ИЛИ у текущего уже >=2 вариантов
            if cur is None or len(cur["options"]) >= 2:
                start_q, qtext = True, mqn.group(2).strip()

        if start_q:
            flush_q()
            cur = {
                "id": f"{pref}-{len(questions)+1:03d}",
                "topic": "all",
                "question": qtext,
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
            pending = mo.group(2)
            mode = "options"
            continue

        # продолжение
        if mode == "options" and pending is not None:
            pending += " " + s
        elif mode == "stem":
            cur["question"] += " " + s

    flush_q()

    # перенумеровать id подряд
    for i, q in enumerate(questions, 1):
        q["id"] = f"{pref}-{i:03d}"
        q["question"] = re.sub(r'\s+', ' ', q["question"]).strip()

    data = {
        "subject_id": subject_id,
        "subject": name,
        "icon": icon,
        "source": f"docs/extracted/{subject_id}_test.txt",
        "topics": [{"id": "all", "title": "Все темы"}],
        "questions": questions,
    }
    out = Path(f"src/data/{subject_id}.json")
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    bad = [(q["id"], len(q["options"])) for q in questions if len(q["options"]) != 4]
    print(f"{subject_id}: вопросов {len(questions)}; не-4-варианта: {bad[:20]}")
    return data

if __name__ == "__main__":
    parse(sys.argv[1], sys.argv[2])
