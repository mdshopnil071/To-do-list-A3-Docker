import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/todolist")

def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
            return conn
        except psycopg2.OperationalError:
            retries -= 1
            time.sleep(2)
    raise Exception("Could not connect to PostgreSQL database.")

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    if os.path.exists("init.sql"):
        with open("init.sql", "r") as f:
            cursor.execute(f.read())
    conn.commit()
    cursor.close()
    conn.close()

class TaskRepository:
    def get_all(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, done FROM tasks ORDER BY id ASC;")
        tasks = cursor.fetchall()
        cursor.close()
        conn.close()
        return [dict(t) for t in tasks]

    def get_by_id(self, task_id: int):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, done FROM tasks WHERE id = %s;", (task_id,))
        task = cursor.fetchone()
        cursor.close()
        conn.close()
        return dict(task) if task else None

    def create(self, title: str):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING id, title, done;", (title, False))
        task = cursor.fetchone()
        conn.commit()
        cursor.close()
        conn.close()
        return dict(task)

    def update(self, task_id: int, title: str = None, done: bool = None):
        existing = self.get_by_id(task_id)
        if not existing:
            return None
        
        new_title = title if title is not None else existing["title"]
        new_done = done if done is not None else existing["done"]

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE tasks SET title = %s, done = %s WHERE id = %s RETURNING id, title, done;",
            (new_title, new_done, task_id)
        )
        task = cursor.fetchone()
        conn.commit()
        cursor.close()
        conn.close()
        return dict(task)

    def delete(self, task_id: int):
        existing = self.get_by_id(task_id)
        if not existing:
            return False
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = %s;", (task_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return True