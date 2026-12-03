
from pathlib import Path
from app.db import get_connection

def init_db():
    sql_path = Path(__file__).parent / "schema.sql"
    sql = sql_path.read_text()

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()
        print("Tables created successfully!")
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()