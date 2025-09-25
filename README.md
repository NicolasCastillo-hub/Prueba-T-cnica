# Prueba Técnica - ETL + API + Agente

## Resumen
Proyecto que implementa:
- ETL: descarga noticias (NewsAPI) y guarda en SQLite.
- API: FastAPI con endpoints para listar y buscar noticias.
- Agente: intérprete de lenguaje natural (OpenAI si hay clave, fallback local si no).

## Requisitos
- Python 3.10+
- Claves en `.env`:
  - NEWSAPI_KEY
  - OPENAI_API_KEY (opcional)
  - PROJECT_TOKEN

## Instalación
```powershell
git clone https://github.com/TU_USUARIO/prueba-tecnica.git
cd "prueba-tecnica"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
