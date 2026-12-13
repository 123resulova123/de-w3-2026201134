# Baza ile elaqe
from sqlalchemy import create_engine

ID = 2026201134
DB_FILE = "fitnes.duckdb"
engine = create_engine(f"duckdb:///{DB_FILE}")
