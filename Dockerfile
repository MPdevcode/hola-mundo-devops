# Imagen base ligera de Python
FROM python:3.12-slim

WORKDIR /app

# Instalar dependencias primero (aprovecha la caché de Docker)
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY app/ .

# Ejecutar con un usuario sin privilegios
RUN useradd --create-home appuser
USER appuser

ENV APP_VERSION=1.1.0
# Render asigna el puerto en la variable PORT; en local se usa 5000
ENV PORT=5000
EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://localhost:{os.environ[\"PORT\"]}/health')" || exit 1

CMD ["python", "app.py"]
