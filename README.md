# Hola Mundo DevOps: de código a Docker Hub

App web "Hola Mundo" en Python (Flask), empaquetada con Docker y publicada en Docker Hub.

- **Imagen en Docker Hub:** https://hub.docker.com/r/mrdev21/hola-mundo-devops
- **App en producción:** https://hola-mundo-devops-7fwl.onrender.com
- **Autor:** Brayan Manuel Beltre Pérez · 2021-1634 · ITLA

## Ciclo DevOps (CI/CD con GitHub Actions)

```
git push → GitHub Actions
   ├─ Job 1: instalar dependencias → pruebas unitarias (pytest)
   ├─ Job 2: docker build → prueba del contenedor → docker push → Docker Hub
   └─ Job 3: API de Render → despliegue de la nueva imagen → verificación en producción
```

| Secret / variable | Dónde se usa |
|---|---|
| `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN` | Login y push a Docker Hub |
| `RENDER_API_KEY`, `RENDER_SERVICE_ID` | Despliegue automático en Render |
| `RENDER_URL` (variable) | Verificación de la app en producción |

## Estructura

```
├── app/
│   ├── app.py              # App Flask: "/" (Hola Mundo) y "/health"
│   └── requirements.txt
├── Dockerfile              # Imagen python:3.12-slim, usuario sin privilegios, healthcheck
└── .github/workflows/
    └── docker-publish.yml  # Build, prueba y push automático a Docker Hub
```

## Ejecutar la imagen publicada

```bash
docker pull mrdev21/hola-mundo-devops:latest
docker run -d -p 5000:5000 mrdev21/hola-mundo-devops:latest
```

Abrir http://localhost:5000

## Hacerlo a mano (GitHub Codespaces)

```bash
docker build -t mrdev21/hola-mundo-devops:latest .
docker run -d -p 5000:5000 --name hola mrdev21/hola-mundo-devops:latest
curl http://localhost:5000/health
docker login -u mrdev21          # pide un Access Token de Docker Hub
docker push mrdev21/hola-mundo-devops:latest
```

## Pruebas unitarias

```bash
pip install -r app/requirements.txt -r requirements-dev.txt
python -m pytest -v tests
```
