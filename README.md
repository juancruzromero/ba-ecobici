# 🚲 ba-ecobici

Plataforma de datos y ML sobre Ecobici, el sistema de bicicletas públicas de Buenos Aires: todo el histórico de viajes, disponibilidad en tiempo real y predicción por estación.

Nace de una pregunta cotidiana: **¿voy y vuelvo del trabajo en bici?** ¿Habrá una bici al salir de casa? ¿Habrá lugar para dejarla al llegar?

- 🧭 [Plan, arquitectura y fases](docs/plan.md)
- 📋 [Requerimientos](docs/requerimientos.md)
- 🧾 [Decisiones (ADRs)](docs/adr/)
- 📈 [Avance en GitHub Projects](https://github.com/users/juancruzromero/projects/2)

## 🚀 Quickstart

**Requisitos:** Docker con Docker Compose, [uv](https://docs.astral.sh/uv/) y `make`.

```bash
make setup             # dependencias de Python
make up                # crea .env con secretos aleatorios y levanta el entorno
make test-integration  # verifica que todo esté sano
```

| Servicio | URL |
|---|---|
| Metabase | http://localhost:3000 |
| Postgres + PostGIS (`warehouse`) | `localhost:5432` |
| Object storage S3 (Garage, bucket `landing`) | http://localhost:3900 |

Los puertos solo se exponen en `127.0.0.1`. Las credenciales están en `.env`, que no se versiona.

## 🛠️ Comandos

`make help` lista todos:

| Comando | Qué hace |
|---|---|
| `make up` / `make down` | Levanta / detiene el entorno (los datos se conservan) |
| `make reset` | Detiene el entorno y borra sus datos |
| `make ps` · `make logs` | Estado y logs (`s=postgres` para un servicio) |
| `make psql` | Consola SQL en el warehouse |
| `make lint` | ruff, sqlfluff y chequeos básicos |
| `make test` · `make test-integration` | Tests unitarios / de integración contra el entorno |

## 📁 Estructura

```
src/ecobici/   código Python (en inglés)
tests/         unitarios e integración
infra/         imagen de Postgres + PostGIS, init de la base y config de Garage
docs/          plan, requerimientos y ADRs
scripts/       utilidades (generación de .env)
```

## 📜 Datos

Fuente: [Buenos Aires Data](https://data.buenosaires.gob.ar/dataset/bicicletas-publicas), licencia [CC-BY-2.5-AR](https://creativecommons.org/licenses/by/2.5/ar/).
