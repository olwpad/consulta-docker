# Arquitectura de consulta-docker

El proyecto tiene dos contenedores que se comunican por una red de Docker.

## Componentes

| Servicio | Contenedor | Qué hace |
|---|---|---|
| `api` | `consulta-api` | API en FastAPI que guarda los items en SQLite. Escucha en el puerto 8000. |
| `cliente` | `consulta-cliente` | Programa de consola en Python que consulta la API. |

- **Red:** `red_consulta` (bridge). El cliente llega a la API por el nombre del servicio, `http://api:8000`, sin usar `localhost`.
- **Volumen:** `api_data`, montado en `/data`. Ahí queda la base `consulta.db`, así que los datos no se pierden si se borra el contenedor.
- **Healthcheck:** la API responde en `/health`. El cliente solo arranca cuando la API está `healthy` (`depends_on` con `condition: service_healthy`).

## Cómo viaja una consulta

```
cliente  --(red_consulta)-->  api:8000  -->  SQLite (/data/consulta.db en el volumen api_data)
```

1. El cliente envía `POST /items` con nombre y descripción.
2. La API guarda el item en SQLite y devuelve su `id`.
3. El cliente pide `GET /items/{id}` y recibe el mismo item: la ida y vuelta funciona.

## Integración continua

Cada cambio que llega a GitHub lo prueban tres herramientas, y las tres hacen lo mismo: construir las dos imágenes, levantar los contenedores y comprobar que el cliente hable con la API.

- **Jenkins:** corre en un contenedor local y revisa la rama `main` con Poll SCM cada 2 minutos.
- **CircleCI:** se ejecuta en cada push.
- **GitHub Actions:** se ejecuta en cada push y pull request. Cuando el cambio entra a `main`, además publica las imágenes en GitHub Container Registry (GHCR).
