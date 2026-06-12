#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Назначить темы вопросам предмета по диапазонам порядковых номеров.
Использование: импортировать set_topics(subject_id, topics) из других скриптов
или запустить готовые конфиги ниже:  python3 agent/set_topics.py <subject_id>
"""
import json, sys
from pathlib import Path

# subject_id -> [(topic_id, "Заголовок", lo, hi), ...]  (lo..hi — 1-based порядковые номера)
TOPICS = {
 "obshchestvoznanie": [
   ("economy", "Экономика", 1, 15),
   ("social", "Социальная сфера", 16, 35),
   ("politics", "Политика и государство", 36, 50),
   ("law", "Право и общество", 51, 70),
 ],
 "informatika": [
   ("prog", "Основы программирования и алгоритмы", 1, 13),
   ("security", "Информационная безопасность", 14, 21),
   ("tech", "Современные технологии", 22, 25),
   ("numbers", "Системы счисления и кодирование", 26, 50),
 ],
 "literatura": [
   ("serebro", "Серебряный век и начало XX века", 1, 18),
   ("sov_proza", "Советская проза", 19, 40),
   ("poetry", "Поэзия XX века", 41, 55),
   ("war_modern", "Литература о войне и современность", 56, 70),
 ],
}

def set_topics(subject_id, topics):
    p = Path(f"src/data/{subject_id}.json")
    d = json.loads(p.read_text(encoding="utf-8"))
    d["topics"] = [{"id": t[0], "title": t[1]} for t in topics]
    qs = d["questions"]
    for i, q in enumerate(qs, 1):
        tid = "all"
        for t in topics:
            if t[2] <= i <= t[3]:
                tid = t[0]; break
        q["topic"] = tid
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{subject_id}: тем {len(topics)}, вопросов {len(qs)}")

if __name__ == "__main__":
    sid = sys.argv[1]
    set_topics(sid, TOPICS[sid])
