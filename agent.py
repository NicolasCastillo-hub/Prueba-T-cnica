import os
import sqlite3
from dotenv import load_dotenv

try:
    from openai import OpenAI
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    USE_OPENAI = True
except Exception:
    USE_OPENAI = False

DB_PATH = "data.db"


def buscar_noticias(keyword, limite=5):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        SELECT title, author, date, url
        FROM news
        WHERE title LIKE ? OR summary LIKE ?
        ORDER BY date DESC
        LIMIT ?
        """,
        (f"%{keyword}%", f"%{keyword}%", limite),
    )
    resultados = cur.fetchall()
    conn.close()
    return resultados


def extraer_keyword(pregunta):
    """Intenta usar OpenAI, si falla usa fallback simple"""
    if USE_OPENAI:
        try:
            resp = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Extrae una sola palabra clave."},
                    {"role": "user", "content": pregunta},
                ],
                max_tokens=20,
            )
            return resp.choices[0].message.content.strip()
        except Exception as e:
            print(f"[Agente] Error con OpenAI ({e}), usando fallback.")
            return pregunta.split()[-1]  # última palabra
    else:
        print("[Agente] Usando fallback local.")
        return pregunta.split()[-1]


def responder_usuario(pregunta):
    keyword = extraer_keyword(pregunta)
    print(f"[Agente] Palabra clave: {keyword}")
    resultados = buscar_noticias(keyword)
    if not resultados:
        return f"No encontré noticias para '{keyword}'."
    salida = "Aquí tienes algunas noticias:\n"
    for r in resultados:
        salida += f"- {r[0]} ({r[2]}) - {r[1]}\n  {r[3]}\n"
    return salida


if __name__ == "__main__":
    print("Agente listo. Escribe tu consulta (o 'salir').")
    while True:
        q = input("Pregunta: ")
        if q.lower() == "salir":
            break
        print(responder_usuario(q))
