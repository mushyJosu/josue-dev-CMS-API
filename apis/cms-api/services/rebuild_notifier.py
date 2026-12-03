import logging
import os
import httpx

logger = logging.getLogger(__name__)

_REPO = os.getenv("GITHUB_REPO", "mushyJosu/josue-dev-frontend")
_TOKEN = os.getenv("GITHUB_TOKEN")
_ENABLED = os.getenv("REBUILD_ENABLED", "false").strip().lower() in {"1", "true", "yes"}


async def notify_content_change(reason: str, blog_id: int | None = None):
    if not _ENABLED or not _TOKEN:
        return
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                f"https://api.github.com/repos/{_REPO}/dispatches",
                headers={
                    "Accept": "application/vnd.github+json",
                    "Authorization": f"Bearer {_TOKEN}",
                    "X-GitHub-Api-Version": "2026-03-10",
                },
                json={
                    "event_type": "content-updated",
                    "client_payload": {"reason": reason, "blog_id": blog_id},
                },
            )
            if response.status_code != 204:
                logger.warning("GitHub respondió %s al disparar el rebuild", response.status_code)
    except Exception as exc:
        logger.warning("No se pudo disparar el rebuild del frontend: %s", exc)
