
import re
import sqlite3

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_FILE = BASE_DIR / "retail_analysis.db"
SQL_FILE = BASE_DIR / "analysis.sql"


def main():

    if not DB_FILE.exists() or not SQL_FILE.exists():
        raise FileNotFoundError("Database or SQL file is missing.")

    sql_text = SQL_FILE.read_text(encoding="utf-8")

    sections = re.split(
        r"(?m)^-- QUERY:\s*(.+)$",
        sql_text
    )

    connection = sqlite3.connect(DB_FILE)

    try:
        for index in range(1, len(sections), 2):

            title = sections[index].strip()
            query = sections[index + 1].strip().rstrip(";")

            if not query:
                continue

            cursor = connection.execute(query)

            print("\n" + "=" * 65)
            print(title)
            print("=" * 65)

            columns = [item[0] for item in cursor.description]

            print(" | ".join(columns))
            print("-" * 65)

            for row in cursor.fetchall():
                print(" | ".join(str(value) for value in row))

    finally:
        connection.close()


if __name__ == "__main__":
    main()
