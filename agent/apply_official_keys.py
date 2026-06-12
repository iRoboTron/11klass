#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Применение ОФИЦИАЛЬНЫХ ключей с сайта-источника (Moodle attestation.7ya-class.ru).
Ключи извлечены из страниц разбора попыток (review.php → "Правильный ответ: ...")
и сопоставлены с нашими вариантами по тексту ответа.

FIX  — официальный ответ отличался от нашего → ставим правильный индекс + флаг проверки
       пояснения (текст пояснения мог обосновывать прежний ответ).
REVIEW — официальный ответ не сопоставился с вариантами (формулы/иная формулировка)
       → помечаем needs_review, ответ оставляем как есть.
"""
import json
from pathlib import Path

NOTE = " ⚠ Ответ исправлен по официальному ключу аттестации — формулировка пояснения может требовать уточнения."

FIX = {
 "himiya": "him-049=1,him-061=1",
 "veroyatnost_statistika": "ver-044=1,ver-070=0",
 "russkiy": "rus-040=3,rus-046=3,rus-036=3",
 "literatura": "lit-015=2,lit-019=1,lit-028=1,lit-053=1",
 "algebra": "alg-017b=0",
 "informatika": "inf-004=1,inf-021=0,inf-031=0,inf-032=1,inf-033=0,inf-047=1",
 "istoriya": "ist-019=1",
 "obshchestvoznanie": "obsh-001=2",
 "geografiya": "geo-001=2,geo-003=2,geo-004=2,geo-005=0,geo-007=2,geo-010=0,geo-011=2,geo-012=3,geo-015=1,geo-019=0,geo-020=0,geo-021=1,geo-022=2,geo-023=0,geo-024=2,geo-025=0,geo-027=1,geo-029=0,geo-030=3,geo-031=1,geo-032=2,geo-033=1,geo-036=1,geo-038=0,geo-039=1,geo-040=2,geo-041=2,geo-043=3,geo-045=2,geo-047=0,geo-048=0,geo-049=1,geo-050=3,geo-052=1,geo-053=3,geo-054=0,geo-055=0,geo-057=2,geo-059=1,geo-062=2,geo-063=2,geo-064=1,geo-065=1,geo-066=2,geo-067=0,geo-068=1,geo-070=2",
 "fizika": "phys-057=1,phys-003=2,phys-030=3,phys-010=0,phys-058=1,phys-060=1,phys-049=1,phys-035=1",
 "biologiya": "bio-004=3,bio-025=0,bio-035=1,bio-048=1,bio-056=3,bio-057=0",
}

REVIEW = {
 "himiya": "him-003,him-004,him-005,him-006,him-007,him-008,him-009,him-010,him-016,him-053,him-015,him-018,him-019,him-022,him-024,him-027,him-028,him-030,him-031,him-032,him-051,him-057,him-058,him-038,him-039,him-040,him-043,him-044,him-045,him-046,him-050",
 "russkiy": "rus-004,rus-048,rus-007,rus-024",
 "literatura": "lit-014",
 "geometriya": "geom-003,geom-011,geom-040,geom-053",
 "informatika": "inf-049",
 "fizika": "phys-064,phys-042,phys-046,phys-041",
 "biologiya": "bio-040,bio-041",
}

def main():
    total_fix = total_rev = 0
    for sid, s in FIX.items():
        pairs = [p for p in s.split(",") if p]
        if not pairs:
            continue
        p = Path(f"src/data/{sid}.json"); d = json.loads(p.read_text(encoding="utf-8"))
        idx = {q["id"]: q for q in d["questions"]}
        cnt = 0
        for pair in pairs:
            qid, val = pair.split("=")
            q = idx.get(qid)
            if not q:
                print(f"  ! {sid}: нет вопроса {qid}"); continue
            newans = int(val)
            if q["answer"] != newans:
                q["answer"] = newans
                q["needs_review"] = True
                if NOTE not in (q.get("explanation") or ""):
                    q["explanation"] = (q.get("explanation") or "") + NOTE
                cnt += 1
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        total_fix += cnt
        print(f"{sid}: исправлено ответов {cnt}")

    for sid, s in REVIEW.items():
        ids = [i for i in s.split(",") if i]
        if not ids:
            continue
        p = Path(f"src/data/{sid}.json"); d = json.loads(p.read_text(encoding="utf-8"))
        idx = {q["id"]: q for q in d["questions"]}
        cnt = 0
        for qid in ids:
            q = idx.get(qid)
            if q and not q.get("needs_review"):
                q["needs_review"] = True; cnt += 1
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        total_rev += cnt
        print(f"{sid}: доп. needs_review {cnt}")

    print(f"\nИТОГО: исправлено ответов {total_fix}, добавлено needs_review {total_rev}")

if __name__ == "__main__":
    main()
