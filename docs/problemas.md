# Problemas reales del proyecto

Seis problemas que aparecieron durante el proyecto: qué vimos, por qué pasó, cómo se resolvió y cómo evitarlo.

| # | Problema | Causa | Solución | Prevención |
|---|---|---|---|---|
| 1 | Builds fallaban con «container name already in use» | Jenkins creaba `consulta-api` y `consulta-cliente` mientras seguían vivos los contenedores locales de la Entrega 1 | Contenedores locales renombrados y proyecto compose propio en el pipeline (`COMPOSE_PROJECT_NAME=consulta-ci`) con `down` en `post/cleanup` | Un nombre de proyecto compose por entorno y `docker compose down -v` al terminar |
| 2 | Jenkins arrancaba con los jobs del ejercicio de clase | Compose nombra el volumen según la carpeta (`jenkins_jenkins_home`), y las dos carpetas se llamaban `jenkins` | `name: jenkins-consulta` en `jenkins/docker-compose.yml` | Definir siempre `name:` cuando hay proyectos parecidos en el mismo equipo |
| 3 | CircleCI quedaba en «Config pending» | El asistente esperaba el `config.yml` en la rama `circleci-project-setup` | Con el trigger «All pushes», un push nuevo a una rama con `.circleci/config.yml` lanzó el pipeline #1 | Crear primero el proyecto en CircleCI y después subir el config |
| 4 | GHCR rechazó la imagen del cliente con «denied» | En la primera publicación GHCR crea el paquete y lo vincula al repo; la subida llegó antes de terminar | Etiqueta `org.opencontainers.image.source` y reintento del job | `permissions: packages: write` y la etiqueta `source` desde el inicio; reintentar la primera vez |
| 5 | Poll SCM no lanzaba builds después de cambiar a `main` | En un Pipeline, el polling compara contra la rama del último build (`feature/jenkins`) | Un «Construir ahora» manual (build #12); desde ahí el polling revisa `main` | Al cambiar rama o URL de un job Pipeline, correr un build manual inicial |
| 6 | Jenkins cerraba la sesión | `docker compose` recrea el contenedor al cambiar plugins o `.env` y se pierden las sesiones | Volver a entrar con «Keep me signed in» | Hacer los cambios de configuración antes de las demostraciones |

El detalle completo y las evidencias (capturas, commits y ejecuciones) están en la sección 9 del documento de la entrega final.
