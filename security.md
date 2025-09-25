# Seguridad del Proyecto

1. Claves y credenciales
- Todas las claves (NEWSAPI_KEY, OPENAI_API_KEY, PROJECT_TOKEN) se almacenan en `.env`.
- `.env` está incluido en `.gitignore` para evitar subirlo a repositorios públicos.
- Si una clave se filtra por error, debe revocarse inmediatamente desde el panel del proveedor.

2. Base de datos
- Se utiliza SQLite local (`data.db`) para facilitar entrega y pruebas.
- `data.db` está en `.gitignore` para no subir datos crudos.
- Para producción, usar un SGBD con autenticación y backups (Postgres, etc).

3. API
- El endpoint `/update/` está protegido por un token (`PROJECT_TOKEN`) enviado en header `x-token`.
- Swagger UI está disponible en local; no exponer Swagger en producción sin controles.

4. Buenas prácticas
- No imprimir claves en logs.
- Rotar claves periódicamente.
- Añadir rate limiting y autenticación si la API se expone públicamente.
