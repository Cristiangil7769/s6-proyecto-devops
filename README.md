# Catálogo Documental Administrativo — Solución DevOps

Solución web multicontenedor reproducible para la gestión y consulta de documentación administrativa interna, desarrollada bajo prácticas de **Infraestructura como Código (IaC)**, **Integración Continua (CI)** y **DevSecOps**.

---

## 1. Arquitectura y Componentes

* **Frontend (`catalogo-frontend`):** Servidor web ligero basado en `nginx:alpine` que entrega la interfaz estática en el puerto local `8080` y actúa como proxy inverso hacia el servicio interno `api:5000`.
* **Backend API (`catalogo-api`):** Microservicio REST desarrollado en `Python 3.12-slim` con `Flask`, ejecutado bajo un usuario sin privilegios (`appuser`) en el puerto interno `5000` (sin exposición directa al host).
* **Red Aislada (`red_catalogo_admin`):** Red tipo `bridge` dedicada que habilita la resolución DNS interna entre contenedores.
* **Persistencia (`datos_catalogo` y `logs_nginx`):** Volúmenes gestionados por Docker para preservar datos y registros de acceso.

## 2. Requisitos Previos

* **Docker Desktop** (con motor WSL 2 activo en Windows o Docker Engine en Linux).
* **Docker Compose** v2+.
* **Git** para control de versiones.

## 3. Instalación y Configuración

1. **Clonar el repositorio:**
   `git clone https://github.com/Cristiangil7769/s6-proyecto-devops.git && cd s6-proyecto-devops`
2. **Configurar variables de entorno:**
   `cp .env.example .env` *(en PowerShell: `Copy-Item .env.example .env`)*
3. **Validar sintaxis declarativa:**
   `docker compose config`

## 4. Ejecución y Verificación Local

1. **Construir y levantar servicios:** `docker compose up -d --build`
2. **Verificar healthchecks:** `docker compose ps` (ambos servicios deben mostrar `Up (healthy)`)
3. **Acceder a la aplicación:** Interfaz web en `http://localhost:8080`, salud en `http://localhost:8080/health` y API en `http://localhost:8080/api/documentos`
4. **Revisar logs y detener:** `docker compose logs -f` y `docker compose down`

## 5. Pruebas Automatizadas e Integración Continua (CI/CD)

* **Pruebas locales:** `docker compose exec api pytest -v`
* **Pipeline GitHub Actions (`.github/workflows/ci-pipeline.yml`):** Ejecuta checkout, validación con `docker compose config`, build de imágenes, pruebas con `pytest`, escaneo de seguridad con **Trivy** (`CRITICAL,HIGH`) y deploy simulado controlado.

## 6. Seguridad y Protección de Datos Sensibles

* **`.env.example`:** Declara las variables requeridas (`FRONTEND_PORT`, `FLASK_ENV`, `APP_VERSION`) con valores referenciales seguros sin exponer secretos.
* **`.gitignore`:** Excluye el archivo `.env` real, cachés de Python (`__pycache__/`, `.pytest_cache/`) y archivos temporales.
* **Mínimo privilegio:** El contenedor `catalogo-api` corre bajo el usuario no root `appuser` y mantiene su puerto `5000` cerrado hacia el exterior.

## 7. Análisis de Resultados y Escaneo DevSecOps

La implementación permitió desacoplar la aplicación en dos servicios independientes orquestados mediante Docker Compose, garantizando el arranque ordenado mediante sondas de salud (`healthcheck` y `depends_on: condition: service_healthy`) y comunicación aislada a través de la red puente `red_catalogo_admin`. Asimismo, el pipeline en GitHub Actions automatizó la validación sintáctica (`docker compose config`), las pruebas unitarias con `pytest` (`3 passed`), el análisis de vulnerabilidades de imágenes con **Trivy** (`CRITICAL,HIGH`) y el despliegue simulado controlado, eliminando intervenciones manuales propensas a error.

## 8. Propuestas de Mejora Continua

* **Servidor WSGI de producción:** Reemplazar el servidor integrado de desarrollo de Flask por **Gunicorn** con múltiples *workers* y habilitar cifrado TLS/HTTPS en Nginx.
* **Persistencia transaccional:** Incorporar un contenedor de base de datos relacional (**PostgreSQL**) conectado a una subred interna de datos y respaldado por el volumen `datos_catalogo`.
* **Gestión avanzada de secretos y registro:** Integrar **GitHub Secrets** y publicar las imágenes versionadas (`v1.0.0`) en **GitHub Container Registry (GHCR)**.
* **Bloqueo estricto DevSecOps:** Configurar Trivy con `--exit-code 1` para detener automáticamente el pipeline ante vulnerabilidades críticas con parche disponible.
