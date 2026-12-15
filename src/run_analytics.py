
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "output" / "crm_warehouse.db"
SQL_PATH = BASE_DIR / "sql" / "analytics.sql"

connection = sqlite3.connect(DB_PATH)

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_content = file.read()

queries = sql_content.split(";")

for index, query in enumerate(queries, start=1):

    if not query.strip():
        continue

    print(f"\n========== QUERY {index} ==========")

    try:
        cursor = connection.execute(query)
        rows = cursor.fetchall()

        print([column[0] for column in cursor.description])

        for row in rows:
            print(row)

    except sqlite3.Error as error:
        print("SQL ERROR:", error)

connection.close()
