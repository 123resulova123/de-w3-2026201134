# (f) En yavas sorgunu tapir, indeksden evvel ve sonra EXPLAIN ANALYZE gosterir
import time

from sqlalchemy import text

from db import engine

FILES = ["a_monthly", "b_top3", "c_growth", "d_unused", "e_scd"]
queries = {n: open(f"queries/{n}.sql", encoding="utf-8").read() for n in FILES}


def measure(conn, sql):
    times = []
    for _ in range(5):
        start = time.perf_counter()
        conn.execute(text(sql)).fetchall()
        times.append(time.perf_counter() - start)
    return sum(times) / len(times)


def plan(conn, sql):
    return "\n".join(str(r[-1]) for r in conn.execute(text("EXPLAIN ANALYZE " + sql)))


with engine.begin() as conn:
    conn.execute(text("DROP INDEX IF EXISTS idx_fact_workout"))

with engine.connect() as conn:
    timings = {n: measure(conn, sql) for n, sql in queries.items()}
    slowest = max(timings, key=timings.get)
    before_plan = plan(conn, queries[slowest])
    before = timings[slowest]

with engine.begin() as conn:
    conn.execute(text("CREATE INDEX idx_fact_workout ON fact_visit (workout_key)"))

with engine.connect() as conn:
    after = measure(conn, queries[slowest])
    after_plan = plan(conn, queries[slowest])

with open("explain_analyze.txt", "w", encoding="utf-8") as f:
    f.write(f"SORGU: {slowest}\n\n=== INDEKSDEN EVVEL ===\n{before_plan}\n"
            f"\n=== INDEKSDEN SONRA ===\n{after_plan}\n")

for name, t in timings.items():
    print(f"{name}: {t * 1000:.1f} ms")
print(f"\nEn yavas: {slowest}")
print(f"Indeksden evvel: {before * 1000:.1f} ms, sonra: {after * 1000:.1f} ms")
print("Planlar explain_analyze.txt faylina yazildi")
