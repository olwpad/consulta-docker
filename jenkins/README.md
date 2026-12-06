# Jenkins para consulta-docker

En esta carpeta está todo lo necesario para levantar Jenkins en un contenedor. Jenkins construye y prueba los contenedores `api` y `cliente` del proyecto cada vez que cambia la rama `main`.

## Requisitos

- Docker Desktop (en Windows, con WSL2) o Docker Engine con Compose.
- El puerto 8080 libre.
- Un token de GitHub de solo lectura (fine-grained, con permiso Contents: read).

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `Dockerfile` | Parte de `jenkins/jenkins:lts-jdk21`, agrega el cliente de Docker con compose e instala los plugins. |
| `plugins.txt` | Plugins: `workflow-aggregator`, `git`, `github`, `junit`, `configuration-as-code`, `job-dsl`, `pipeline-graph-view` y `docker-workflow`. |
| `jenkins.yaml` | Configuración como código (JCasC): usuario, credencial `github-token` y el job `consulta-docker` con Poll SCM. |
| `docker-compose.yml` | Levanta el contenedor `jenkins-consulta` con el volumen `jenkins_home` y el socket de Docker. |
| `.env.example` | Plantilla de variables. Se copia como `.env`, que no se sube al repositorio. |

## Cómo levantarlo

```bash
cd jenkins
cp .env.example .env      # en PowerShell: Copy-Item .env.example .env
# editar .env: cambiar la clave y pegar el GITHUB_TOKEN
docker compose up -d --build
```

Después se entra a http://localhost:8080 con el usuario y la clave del `.env`. No aparece el asistente de instalación porque JCasC ya deja todo configurado.

## Cómo funciona el pipeline

El job `consulta-docker` lee el `Jenkinsfile` de la raíz del repositorio:

1. **Checkout:** trae el código de GitHub.
2. **Build:** construye las imágenes de `api` y `cliente` con Docker Compose.
3. **Test:** levanta los contenedores, prueba que el cliente hable con la API por `http://api:8000` y corre las pruebas con pytest. El reporte JUnit aparece en *Test Result*.
4. **post:** guarda los reportes y apaga los contenedores.

**Disparo automático:** Poll SCM revisa la rama `main` cada 2 minutos (`H/2 * * * *`). Se usa polling y no webhook porque este Jenkins corre en un equipo local y GitHub no tiene una dirección pública a la cual avisarle.

## Seguridad

- El token de GitHub solo está en `.env` y Jenkins lo guarda cifrado como credencial. No aparece en el código.
- Montar `/var/run/docker.sock` le da a Jenkins control sobre el Docker del equipo (equivale a ser root). Es aceptable en un laboratorio local, no en un servidor compartido.

## Apagar

```bash
docker compose down       # conserva el historial de builds
docker compose down -v    # borra también el volumen jenkins_home
```
