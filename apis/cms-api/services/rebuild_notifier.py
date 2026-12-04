import logging
import os
import httpx

logger = logging.getLogger(__name__)


async def notify_content_change(reason: str, blog_id: int | None = None) -> dict:
    """Dispara repository_dispatch en GitHub Actions y devuelve el resultado."""
    repo = os.getenv("GITHUB_REPO", "mushyJosu/josue-dev-frontend").strip()
    token = os.getenv("GITHUB_TOKEN", "").strip()
    enabled = os.getenv("REBUILD_ENABLED", "false").strip().lower() in {"1", "true", "yes"}

    if not enabled:
        logger.info("Rebuild omitido (%s): REBUILD_ENABLED está desactivado", reason)
        return {"enabled": False, "triggered": False, "status_code": None, "detail": "REBUILD_ENABLED está desactivado en cms-api"}
    if not token:
        logger.warning("Rebuild omitido (%s): falta GITHUB_TOKEN", reason)
        return {"enabled": True, "triggered": False, "status_code": None, "detail": "Falta GITHUB_TOKEN en cms-api"}

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                f"https://api.github.com/repos/{repo}/dispatches",
                headers={
                    "Accept": "application/vnd.github+json",
                    "Authorization": f"Bearer {token}",
                    "X-GitHub-Api-Version": "2022-11-28",
                },
                json={
                    "event_type": "content-updated",
                    "client_payload": {"reason": reason, "blog_id": blog_id},
                },
            )
            if response.status_code == 204:
                logger.info("Rebuild disparado en %s (%s)", repo, reason)
                return {"enabled": True, "triggered": True, "status_code": 204, "detail": "Rebuild iniciado en GitHub Actions"}

            detail = f"GitHub respondió {response.status_code} al disparar el rebuild"
            logger.warning("%s: %s", detail, response.text[:200])
            return {"enabled": True, "triggered": False, "status_code": response.status_code, "detail": detail}
    except Exception as exc:
        detail = f"No se pudo disparar el rebuild del frontend: {exc}"
        logger.warning(detail)
        return {"enabled": True, "triggered": False, "status_code": None, "detail": detail}
