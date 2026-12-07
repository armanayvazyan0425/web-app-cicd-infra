import os
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )

@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, count INT NOT NULL);")
    cur.execute("SELECT count FROM visits WHERE id = 1;")
    row = cur.fetchone()
    if row is None:
        count = 1
        cur.execute("INSERT INTO visits (id, count) VALUES (1, %s);", (count,))
    else:
        count = row[0] + 1
        cur.execute("UPDATE visits SET count = %s WHERE id = 1;", (count,))
    conn.commit()
    cur.close()
    conn.close()
    return f"<h1>Hello! Visitor count: {count}</h1>"
