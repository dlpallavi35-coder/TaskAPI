import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

conn = psycopg2.connect(
    DATABASE_URL,
    cursor_factory=RealDictCursor
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL
)
""")
conn.commit()

cursor.execute("SELECT COUNT(*) AS count FROM tasks")
count = cursor.fetchone()["count"]

if count == 0:
    cursor.executemany(
        "INSERT INTO tasks (title, done) VALUES (%s, %s)",
        [
            ("Buy Milk", False),
            ("Study FastAPI", True),
            ("Finish Assignment", False),
        ],
    )
    conn.commit()