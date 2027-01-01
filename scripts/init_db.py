from pathlib import Path
from app.db import connection

# Find schema.sql from this file's location
ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "infra" / "schema.sql"


def create_tables():
    # 1. Read the SQL file
    sql = SCHEMA.read_text()
    if not sql.strip():
        raise RuntimeError("infra/schema.sql is empty")

    # 2. Connect to the database and run the SQL
    with connection() as conn:
        conn.execute(sql)

    # 3. Tell us it worked
    print("Tables created successfully.")


if __name__ == "__main__":
    create_tables()
