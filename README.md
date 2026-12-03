# InfraGuard: Microservices in Containers

A hands-on DevOps lab: two small services that talk to each other over HTTP, each packaged in its own container and connected through a user-defined network using Podman.

## What it does

- **quotes-api**: a Flask service that returns a random quote as JSON (`GET /quote`) and exposes a health endpoint (`GET /health`).
- **web**: a Flask service that calls the API and renders the quote on a web page.

## Architecture

            Podman network: infraguard
    ┌─────────────────────────────────────┐
    │                                     │
  Browser ──► web (:3000) ──► quotes-api (:5000)
    │ │ │
    │ QUOTES_URL=http://quotes-api:5000/quote
    └─────────────────────────────────────┘

- Only `web` is published to the host (port 3000).
- `web` finds the API by **container name** (`quotes-api`) through the network's built-in DNS, not by IP address.
- The API URL is injected through the `QUOTES_URL` environment variable, not hardcoded.

