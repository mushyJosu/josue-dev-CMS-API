# Josue Dev Platform — APIs

Monorepo de las 3 APIs FastAPI del portafolio/blog. Los frontends están en
`mushyJosu/josue-dev-frontend` (GitHub Pages).

## Estructura

- `apis/cms-api` — blogs, posts, landing y autenticación Bearer JWT.
- `apis/metrics-api` — visitas (`POST /api/v1/visits`, público) y métricas GraphQL (`/graphql`, protegido).
- `apis/builder-api` — generación de builds, preview y ZIP (protegido con Bearer).

La persistencia es PostgreSQL en Supabase (un proyecto compartido por las 3 APIs); los datos sobreviven a reinicios y redespliegues.

## Puertos locales

| Servicio | URL |
|---|---|
| CMS API | http://localhost:8001 |
| Métricas API | http://localhost:8002 |
| Builder API | http://localhost:8003 |

## Configuración

```bash
cp .env.example .env
python3 -m venv .venv && source .venv/bin/activate
npm run setup:apis
```

Genera `JWT_SECRET` con `openssl rand -hex 32` y usa el mismo valor en las 3 APIs.
Configura `DATABASE_URL` con la cadena pooler de tu proyecto de Supabase (puerto 6543).
Las APIs cargan el `.env` de la raíz automáticamente (vía `python-dotenv`).

## Ejecución

```bash
npm run dev:cms
npm run dev:metrics
npm run dev:builder
```

## Despliegue

`render.yaml` define los 3 Web Services gratuitos. En Render:
1. New → Blueprint → seleccionar este repo.
2. Completar los valores `sync: false` (secretos, `DATABASE_URL` de Supabase y `PUBLIC_BASE_URL`).
3. `CORS_ORIGINS` debe incluir `https://mushyjosu.github.io`.

`GITHUB_REPO`, `GITHUB_TOKEN` y `REBUILD_ENABLED` solo aplican a `cms-api`: al guardar
contenido se dispara `repository_dispatch` sobre el repo frontend para regenerar el sitio estático.

## Verificación

```bash
curl http://localhost:8001/docs
curl http://localhost:8002/docs
curl http://localhost:8003/docs
```
