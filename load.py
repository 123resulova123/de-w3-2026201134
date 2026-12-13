# Sxemi yaradir ve olcu cedvellerini yukleyir. Butun sorgular parametrlidir.
import csv
import os
import re
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import text

from db import DB_FILE, ID, engine


def read(name):
    with open(f"fitnes_{name}_{ID}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


people, items, events = read("people"), read("items"), read("events")

if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

# 1) cedvelleri yarat
with open("schema.sql", encoding="utf-8") as f:
    ddl = re.sub(r"--.*", "", f.read())
with engine.begin() as conn:
    for statement in ddl.split(";"):
        if statement.strip():
            conn.execute(text(statement))

# 2) dim_date: datanin ilk tarixinden son tarixine qeder
dates = [date.fromisoformat(e["event_date"]) for e in events]
day, last = date(min(dates).year, 1, 1), max(dates)
calendar = []
while day <= last:
    calendar.append({"k": int(day.strftime("%Y%m%d")), "d": day,
                     "y": day.year, "m": day.month, "dd": day.day})
    day += timedelta(days=1)

branches = sorted({p["branch"] for p in people} | {e["branch"] for e in events})

with engine.begin() as conn:
    conn.execute(text("INSERT INTO dim_date VALUES (:k, :d, :y, :m, :dd)"), calendar)
    conn.execute(text("INSERT INTO dim_branch VALUES (:k, :n)"),
                 [{"k": i, "n": name} for i, name in enumerate(branches, 1)])
    conn.execute(text("INSERT INTO dim_workout VALUES (:k, :i, :t, :c, :p)"),
                 [{"k": int(r["item_id"]), "i": int(r["item_id"]), "t": r["title"],
                   "c": r["category"], "p": Decimal(r["price"])} for r in items])
    conn.execute(
        text("INSERT INTO dim_member VALUES (:k, :pid, :n, :b, :pl, :vf, :vt, TRUE)"),
        [{"k": int(r["person_id"]), "pid": int(r["person_id"]), "n": r["name"],
          "b": r["branch"], "pl": r["plan"], "vf": date(2026, 1, 1),
          "vt": date(9999, 12, 31)} for r in people])

with engine.connect() as conn:
    for table in ["dim_date", "dim_branch", "dim_workout", "dim_member"]:
        print(table, conn.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar())
