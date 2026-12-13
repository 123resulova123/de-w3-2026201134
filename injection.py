# Tapsiriq 6: yalniz oz lokal test bazamizda SQL injection numayisi ve duzelisi
from sqlalchemy import text

from db import engine


def search_unsafe(branch):
    # SEHV: istifadecinin yazdigi metn birbasa SQL-e yapisdirilir
    sql = "SELECT name, branch FROM dim_member WHERE is_current AND branch = '" + branch + "'"
    with engine.connect() as conn:
        return conn.execute(text(sql)).fetchall()


def search_safe(branch):
    # DUZGUN: metn parametr kimi gonderilir, SQL kodu kimi icra olunmur
    sql = text("SELECT name, branch FROM dim_member WHERE is_current AND branch = :branch")
    with engine.connect() as conn:
        return conn.execute(sql, {"branch": branch}).fetchall()


attack = "' OR '1'='1"
for title, func in [("Tehlukeli funksiya", search_unsafe), ("Parametrli funksiya", search_safe)]:
    print(f"\n{title}")
    print("  normal giris 'Yasamal':", len(func("Yasamal")), "setir")
    print(f"  hucum girisi {attack!r}:", len(func(attack)), "setir")
