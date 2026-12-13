# SCD tip 2: deyisiklikleri dim_member-e tetbiq edir, sonra fact_visit-i yukleyir.
import sys
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import text

from db import engine
from load_files import read

with engine.connect() as conn:
    if conn.execute(text("SELECT COUNT(*) FROM dim_member")).scalar() != 800:
        sys.exit("Evvelce 'python load.py' isledin, sonra 'python scd.py'")

changes = sorted(read("changes"), key=lambda r: r["changed_at"])
new_versions = same_day = skipped = 0

with engine.begin() as conn:
    next_key = conn.execute(text("SELECT MAX(member_key) FROM dim_member")).scalar() + 1
    for c in changes:
        pid, when = int(c["person_id"]), date.fromisoformat(c["changed_at"])
        cur = conn.execute(text(
            "SELECT member_key, name, branch, plan, valid_from FROM dim_member "
            "WHERE person_id = :pid AND is_current"), {"pid": pid}).one()
        new = {"b": c["new_branch"], "pl": c["new_plan"]}
        if (cur.branch, cur.plan) == (new["b"], new["pl"]):
            skipped += 1          # hec ne deyismeyib, yeni versiya lazim deyil
        elif cur.valid_from == when:
            conn.execute(text("UPDATE dim_member SET branch = :b, plan = :pl WHERE member_key = :k"),
                         {**new, "k": cur.member_key})
            same_day += 1         # eyni gunde ikinci deyisiklik
        else:
            conn.execute(text("UPDATE dim_member SET valid_to = :vt, is_current = FALSE "
                              "WHERE member_key = :k"),
                         {"vt": when - timedelta(days=1), "k": cur.member_key})
            conn.execute(text("INSERT INTO dim_member VALUES "
                              "(:k, :pid, :n, :b, :pl, :vf, :vt, TRUE)"),
                         {**new, "k": next_key, "pid": pid, "n": cur.name,
                          "vf": when, "vt": date(9999, 12, 31)})
            next_key += 1
            new_versions += 1

print(f"Deyisiklik: {len(changes)}, yeni versiya: {new_versions}, "
      f"eyni gun: {same_day}, kecilen: {skipped}")

# fact_visit: her ziyarete hemin TARIXDE quvvede olan uzv versiyasi baglanir
price = {int(r["item_id"]): Decimal(r["price"]) for r in read("items")}
with engine.connect() as conn:
    versions = {}
    for r in conn.execute(text("SELECT person_id, member_key, valid_from, valid_to FROM dim_member")):
        versions.setdefault(r.person_id, []).append(r)
    branch_key = {r.branch_name: r.branch_key for r in conn.execute(text("SELECT * FROM dim_branch"))}

facts = []
for e in read("events"):
    d, item, qty = date.fromisoformat(e["event_date"]), int(e["item_id"]), int(e["quantity"])
    member = next(v.member_key for v in versions[int(e["person_id"])]
                  if v.valid_from <= d <= v.valid_to)
    facts.append({"e": int(e["event_id"]), "d": int(d.strftime("%Y%m%d")), "m": member,
                  "w": item, "b": branch_key[e["branch"]], "q": qty, "a": price[item] * qty})

print("fact_visit yuklenir, 1-3 deqiqe gozleyin...")
with engine.begin() as conn:
    conn.execute(text("INSERT INTO fact_visit VALUES (:e, :d, :m, :w, :b, :q, :a)"), facts)

with engine.connect() as conn:
    for table in ["dim_date", "dim_branch", "dim_workout", "dim_member", "fact_visit"]:
        print(table, conn.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar())
