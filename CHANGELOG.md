# Historial de cambios

Todos los cambios importantes del proyecto se registran aquí.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [versionado semántico](https://semver.org/lang/es/).

## [3.0.1] - 2026-12-06 (Demostración de la sustentación)

### Cambiado
- La API reporta la versión 3.0.1 (`api/main.py`). Es el cambio de la demostración del video: entró por el PR #16, Jenkins lo construyó solo (build #13, disparado por Poll SCM) y GitHub Actions y CircleCI pasaron en verde.

### Añadido
- `docs/arquitectura.md`: arquitectura del proyecto (Erica López, PR #12 y #13).
- `jenkins/README.md`: cómo levantar el servidor Jenkins (Diana Quiroz, PR #14 y #15).
- README: imágenes publicadas en GHCR, historial de versiones y estructura actualizada.

## [3.0.0] - 2026-12-05 (Entrega final)

### Añadido
- CircleCI (`.circleci/config.yml`): construye la api y el cliente con docker compose en cada push, corre las pruebas pytest dentro del cliente y publica el reporte de pruebas.
- GitHub Actions publica las imágenes de api y cliente en GitHub Container Registry (`ghcr.io/olwpad/consulta-docker-api` y `ghcr.io/olwpad/consulta-docker-client`) cuando las pruebas pasan.
- Sección de CircleCI en el README.

### Corregido
- La consulta de un item por id buscaba `id + 1` y devolvía 404 (`test_crear_y_consultar` lo detectó en Jenkins, GitHub Actions y CircleCI).

## [2.0.0] - 2026-12-05 (Jenkins)

### Añadido
- `Jenkinsfile` con las etapas Checkout, Build y Test y bloque `post` (logs, artefactos, reporte JUnit y apagado del compose).
- Servidor Jenkins en contenedor (`jenkins/`): imagen `jenkins/jenkins:lts-jdk21` con Docker CLI y compose, plugins (Git, GitHub, Pipeline, Docker Pipeline, JUnit, JCasC, Job DSL, Pipeline Graph View) y configuración como código (`jenkins.yaml`).
- Job `consulta-docker` creado por JCasC con disparo automático por Poll SCM (`H/2 * * * *`) y credencial `github-token` leída del `.env`, nunca escrita en el código.
- Prueba de comunicación cliente → `http://api:8000` dentro de `red_consulta` (health, crear, consultar y red).
- Pruebas pytest del cliente (`client/test_cliente.py`) con reporte JUnit en Jenkins.
- Sección de Jenkins en el README.

### Corregido
- La ruta `GET /items/{id}` se había renombrado a `/item/{id}` y rompía el cliente; se restauró.

## [1.0.0] - 2026-11-07 (Entrega 1)

### Añadido
- Servicio `api`: FastAPI con persistencia en SQLite y endpoints `/health` e `/items`.
- Servicio `cliente`: consola en Python (urllib) que consume la API por nombre de servicio.
- Dockerfile para cada servicio y `docker-compose.yml` con red `red_consulta`, volumen, healthcheck y `depends_on`.
- GitHub Actions que construye los contenedores y prueba la comunicación de ida y vuelta.
- README con estructura, configuración, flujo de ramas e integrantes.

### Corregido
- docker compose funciona sin archivo `.env` (valores por defecto en las variables).

[3.0.1]: https://github.com/olwpad/consulta-docker/compare/v3.0.0...v3.0.1
[3.0.0]: https://github.com/olwpad/consulta-docker/compare/v2.0.0...v3.0.0
[2.0.0]: https://github.com/olwpad/consulta-docker/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/olwpad/consulta-docker/releases/tag/v1.0.0
