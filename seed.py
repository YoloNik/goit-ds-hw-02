import sqlite3
from faker import Faker
from pathlib import Path

DB_PATH = Path("DB/task_manager.db")
SQL_PATH = Path("DB/SQL/create_tables.sql")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    with open(SQL_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def seed_data():
    fake = Faker()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # add statuses
    statuses = [('new',), ('in progress',), ('completed',)]
    cur.executemany("INSERT OR IGNORE INTO status (name) VALUES (?);", statuses)

    # add users
    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        cur.execute("INSERT OR IGNORE INTO users (fullname, email) VALUES (?, ?);", (fullname, email))

    # add tasks
    cur.execute("SELECT id FROM users;")
    user_ids = [row[0] for row in cur.fetchall()]
    cur.execute("SELECT id FROM status;")
    status_ids = [row[0] for row in cur.fetchall()]

    for _ in range(30):
        title = fake.sentence(nb_words=4)
        description = fake.text(max_nb_chars=60)
        status_id = fake.random_element(status_ids)
        user_id = fake.random_element(user_ids)
        cur.execute(
            "INSERT INTO tasks (title, description, status_id, user_id) VALUES (?, ?, ?, ?);",
            (title, description, status_id, user_id)
        )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    seed_data()
    print("Database initialized and filled with data.")
