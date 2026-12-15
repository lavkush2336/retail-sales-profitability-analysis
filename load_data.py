
import csv
import re
import sqlite3

from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

CSV_FILE = BASE_DIR / "data" / "Sample - Superstore.csv"
DB_FILE = BASE_DIR / "retail_analysis.db"


def normalize_column(name):
    """Convert CSV column headings into SQL-friendly names."""
    return re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")



def parse_date(value):
    """Convert dates into a consistent YYYY-MM-DD format."""

    formats = (
        "%m/%d/%Y",
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y"
    )

    for fmt in formats:
        try:
            return datetime.strptime(
                value.strip(), fmt
            ).date().isoformat()
        except ValueError:
            continue

    raise ValueError(f"Unrecognized date: {value}")



def main():

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

    with CSV_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        rows = []

        required_columns = {
            "row_id", "order_id", "order_date", "ship_date",
            "ship_mode", "customer_id", "customer_name",
            "segment", "country_region", "city", "state_province",
            "postal_code", "region", "product_id", "category",
            "sub_category", "product_name", "sales", "quantity",
            "discount", "profit"
        }

        actual_columns = {
            normalize_column(column)
            for column in reader.fieldnames
        }

        missing = required_columns - actual_columns

        if missing:
            raise ValueError(f"Missing CSV columns: {missing}")

        for raw in reader:

            row = {
                normalize_column(key): (value or "").strip()
                for key, value in raw.items()
            }

            rows.append((
                int(row["row_id"]),
                row["order_id"],
                parse_date(row["order_date"]),
                parse_date(row["ship_date"]),
                row["ship_mode"],
                row["customer_id"],
                row["customer_name"],
                row["segment"],
                row["country_region"],
                row["city"],
                row["state_province"],
                row["postal_code"] or None,
                row["region"],
                row["product_id"],
                row["category"],
                row["sub_category"],
                row["product_name"],
                float(row["sales"]),
                int(row["quantity"]),
                float(row["discount"]),
                float(row["profit"])
            ))

    connection = sqlite3.connect(DB_FILE)

    connection.execute("DROP TABLE IF EXISTS orders")

    connection.execute("""
        CREATE TABLE orders (
            row_id INTEGER,
            order_id TEXT,
            order_date TEXT,
            ship_date TEXT,
            ship_mode TEXT,
            customer_id TEXT,
            customer_name TEXT,
            segment TEXT,
            country_region TEXT,
            city TEXT,
            state_province TEXT,
            postal_code TEXT,
            region TEXT,
            product_id TEXT,
            category TEXT,
            sub_category TEXT,
            product_name TEXT,
            sales REAL,
            quantity INTEGER,
            discount REAL,
            profit REAL
        )
    """)

    connection.executemany("""
        INSERT INTO orders VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
    """, rows)

    connection.commit()

    count = connection.execute(
        "SELECT COUNT(*) FROM orders"
    ).fetchone()[0]

    print("Database created successfully!")
    print("Records imported:", count)
    print("Database location:", DB_FILE)

    connection.close()


if __name__ == "__main__":
    main()
