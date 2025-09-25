
from fastapi import FastAPI, HTTPException, Header, Query
from dotenv import load_dotenv
import os, sqlite3, subprocess, sys

load_dotenv()
TOKEN = os.getenv("PROJECT_TOKEN", "NRCP2006#")

app = FastAPI(title="News API - Prueba Técnica")

def get_db():
    conn = sqlite3.connect("data.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/news/")
def list_news(author: str | None = Query(None, description="Filtrar por autor")):
    conn = get_db()
    cursor = conn.cursor()

    if author:
        cursor.execute("SELECT * FROM news WHERE author LIKE ?", (f"%{author}%",))
    else:
        cursor.execute("SELECT * FROM news")

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]

@app.get("/news/")
def list_news(limit: int = Query(100, ge=1, le=1000)):
    conn = get_db()
    rows = conn.execute("SELECT id, title, author, date, summary, url FROM news ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return [dict(r) for r in rows]

@app.get("/news/{item_id}")
def get_news(item_id: int):
    conn = get_db()
    row = conn.execute("SELECT id, title, author, date, summary, url FROM news WHERE id = ?", (item_id,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return dict(row)

@app.get("/search/")
def search_news(q: str = Query(..., min_length=1), author: str = None, limit: int = 10):
    conn = get_db()
    sql = "SELECT id, title, author, date, summary, url FROM news WHERE (title LIKE ? OR summary LIKE ?)"
    params = (f"%{q}%", f"%{q}%")
    if author:
        sql += " AND author LIKE ?"
        params = params + (f"%{author}%",)
    sql += " ORDER BY id DESC LIMIT ?"
    params = params + (limit,)
    rows = conn.execute(sql, params).fetchall()
    return [dict(r) for r in rows]

@app.post("/update/")
def update_data(x_token: str = Header(None)):
    if x_token != TOKEN:
        raise HTTPException(status_code=403, detail="Invalid token")
    # Ejecutar el ETL usando el mismo intérprete de Python (sys.executable)
    subprocess.run([sys.executable, "etl/etl.py"], check=False)
    return {"status": "ETL ejecutado (revisa logs)"}
