# InfraGuard: Microservices with Compose

A hands-on DevOps lab: a small quotes application split into three services and started with a single command using Podman (or Docker) Compose.

## Services

| Service | Role | Exposed |
|---------|------|---------|
| `web` | Flask page that shows a random quote and has a form to add new ones | `localhost:3000` |
| `quotes-api` | Flask JSON API (`GET /quote`, `POST /quote`, `GET /health`) | internal only |
| `db` | PostgreSQL with a named volume for persistence | internal only |

## Architecture

Browser --> web (:3000) --> quotes-api (:5000) --> db (:5432)
|
volume: pgdata


- Services find each other by **service name** on the Compose network.
- `quotes-api` waits until the database health check passes (`depends_on: condition: service_healthy`).
- Credentials live in a `.env` file that is **not** committed. A template is provided as `.env.example`.
- Quotes are stored in the `pgdata` volume, so they survive `down` and `up`.

