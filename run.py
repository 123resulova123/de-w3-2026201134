# Istifade: python run.py queries/fayl.sql
import sys

from sqlalchemy import text

from db import engine

with open(sys.argv[1], encoding="utf-8") as f:
    sql = f.read()

with engine.connect() as conn:
    result = conn.execute(text(sql))
    print(" | ".join(result.keys()))
    rows = result.fetchall()
    for row in rows[:15]:
        print(" | ".join(str(v) for v in row))
    print(f"({len(rows)} setir, ilk {min(len(rows), 15)} gosterildi)")
