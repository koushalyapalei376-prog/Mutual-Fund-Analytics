
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bluestock_mf.db"
QUERY_PATH = BASE_DIR / "sql" / "queries.sql"

connection = sqlite3.connect(DB_PATH)

sql_text = QUERY_PATH.read_text(encoding="utf-8")

queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

print("Total SQL queries:", len(queries))

for number, query in enumerate(queries, start=1):

    print("\n" + "=" * 60)
    print(f"QUERY {number}")
    print("=" * 60)

    cursor = connection.execute(query)

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    print("Columns:", columns)
    print("Number of result rows:", len(rows))

    for row in rows[:10]:
        print(row)

    if len(rows) > 10:
        print("... additional rows not displayed")

connection.close()

print("\nALL SQL QUERIES EXECUTED SUCCESSFULLY")
