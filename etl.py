
from dotenv import load_dotenv
import os, requests, sqlite3

load_dotenv()
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

URL_TEMPLATE = "https://newsapi.org/v2/everything?q=news&pageSize=100&language=en&apiKey={key}"

def extract_data():
    if not NEWSAPI_KEY:
        raise RuntimeError("No NEWSAPI_KEY found in .env")
    url = URL_TEMPLATE.format(key=NEWSAPI_KEY)
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    return data.get("articles", [])

def transform(articles):
    normalized = []
    for a in articles:
        normalized.append({
            "title": a.get("title") or "",
            "author": a.get("author") or "",
            "date": a.get("publishedAt") or "",
            "summary": a.get("description") or "",
            "url": a.get("url") or ""
        })
    return normalized

def load_db(records):
    conn = sqlite3.connect("data.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            date TEXT,
            summary TEXT,
            url TEXT UNIQUE
        )
    """)
    inserted = 0
    for r in records:
        try:
            cur.execute(
                "INSERT OR IGNORE INTO news (title, author, date, summary, url) VALUES (?, ?, ?, ?, ?)",
                (r["title"], r["author"], r["date"], r["summary"], r["url"])
            )
            if cur.rowcount:
                inserted += 1
        except Exception as e:
            print("Error insert:", e)
    conn.commit()
    conn.close()
    return inserted

if __name__ == "__main__":
    print("ETL: extrayendo datos...")
    arts = extract_data()
    print(f"ETL: {len(arts)} artículos obtenidos.")
    recs = transform(arts)
    n = load_db(recs)
    print(f"ETL: {n} nuevos registros insertados en data.db")
