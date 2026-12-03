# Josue Dev Platform

Plataforma unificada (monorepo) para el portafolio y blog personal **Josue Dev** (español). Incluye 3 APIs FastAPI (copias integradas), un sitio público en Astro+React y un panel de administración en React+Vite.

## Estructura

- `apis/cms-api` — API CMS (blogs, posts, landing) + auth Bearer JWT. Seed inicial: blog por defecto **#1 "Josue Dev"** y landing base.
- `apis/metrics-api` — Registro de visitas (`POST /api/v1/visits`, público) y métricas por **GraphQL** (`/graphql`, protegido con Bearer).
- `apis/builder-api` — Generación de build/preview y descarga de ZIP (protegido con Bearer).
- `apps/public-web` — Sitio público (Astro, SSR, React islands): landing + posts en estado `LISTO`, tema claro/oscuro, animaciones on-scroll y tracking de visitas.
- `apps/admin` — Panel CMS (React+Vite SPA): login, CRUD blogs/posts/landing, estados, métricas GraphQL y Build/Preview.

## Puertos (desarrollo)

| Servicio      | URL                        |
|---------------|----------------------------|
| CMS API       | http://localhost:8001      |
| Métricas API  | http://localhost:8002      |
| Builder API   | http://localhost:8003      |
| Sitio público | http://localhost:4321      |
| Admin         | http://localhost:5173      |

## Requisitos

- Node.js 18+ y npm
- Python 3.10+

## Configuración

1. Variables de entorno:
   - Crea el archivo de la raíz: `cp .env.example .env` y edítalo. **Mismas credenciales/JWT en las 3 APIs**.
   - Define `ADMIN_USERNAME`, `ADMIN_PASSWORD` y `JWT_SECRET`. Genera el secreto con: `openssl rand -hex 32`.
   - Las APIs cargan automáticamente ese `.env` (vía `python-dotenv`). El archivo `.env` está ignorado por Git y no debe versionarse.
   - Admin: `apps/admin/.env` (ya incluido desde `.env.example`)
   - Público: `apps/public-web/.env` (ya incluido desde `.env.example`)

2. Instalar dependencias de APIs (recomendado en un venv):
   ```bash
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r apis/cms-api/requirements.txt -r apis/metrics-api/requirements.txt -r apis/builder-api/requirements.txt
   ```

3. Instalar dependencias de frontends:
   ```bash
   npm run install:apps
   # o por separado: (cd apps/admin && npm install) && (cd apps/public-web && npm install)
   ```

## Ejecución (desarrollo)

Levanta cada servicio en una terminal (desde la raíz, con el venv activo para las APIs):

```bash
npm run dev:cms       # :8001
npm run dev:metrics   # :8002
npm run dev:builder   # :8003
npm run dev:admin     # :5173
npm run dev:public    # :4321
```

- **Admin:** http://localhost:5173 — inicia sesión con las credenciales definidas en tu `.env`.
- **Público:** http://localhost:4321 — muestra landing y posts `LISTO` del blog por defecto (#1) y registra visitas.

## Integración y decisiones

- **Auth (Bearer JWT):** login en `/api/v1/auth/login` (CMS/Metrics/Builder). Admin obtiene tokens y los envía como `Authorization: Bearer <token>`. `POST /api/v1/visits` en métricas es **público** para el sitio; `/graphql` de métricas protegido.
- **Métricas:** el dashboard del admin consulta **directamente** `metrics-api/graphql` (`metricas(blogId, desde, hasta)`); se ignora el endpoint mock de métricas del CMS.
- **Build/Preview:** el admin envía snapshot (landing + posts `LISTO`) a `builder-api` (`POST /api/v1/builds`), muestra `preview_url`/páginas y permite descargar ZIP. `preview_url` apunta a `PUBLIC_BASE_URL` (localhost en dev).
- **Contenido:** un solo blog por defecto (id 1), sembrado al iniciar el CMS; el público renderiza posts en estado `LISTO` + landing.
- **Sitio público:** SSR/híbrido (fetch en runtime) para reflejar cambios; tracking con `visitor_id` anónimo en `localStorage` vía `POST /visits`.

## Funcionalidad del Admin

- CRUD de blogs y posts (borrador/listo, marcar listo/volver a borrador, eliminar, slug/contenido, paginado/listado).
- Edición de landing (headline, summary, secciones con orden único).
- Dashboard de métricas (GraphQL).
- Disparo de Build/Preview y descarga de archivo.

## Build / verificación

```bash
npm run build:admin
npm run build:public
```

> Nota: el build de `public-web` requiere acceso al CMS en runtime/SSR para algunas rutas; asegúrate de tener las APIs levantadas si validas el flujo completo.

## Limitaciones conocidas

- **Persistencia en memoria:** CMS, métricas y builds (metadatos) se almacenan en memoria; los datos se pierden al reiniciar las APIs.
- Las copias en `apis/` son las usadas por la plataforma; los originales en `~/Descargas/` no se modifican.
- CORS configurado para orígenes locales de dev (`http://localhost:4321,http://localhost:5173`).
