from fastapi import APIRouter, Depends, HTTPException
from auth import get_current_user
from services.rebuild_notifier import notify_content_change

router = APIRouter(tags=["Rebuild"])


@router.post("/rebuild", dependencies=[Depends(get_current_user)])
async def trigger_rebuild():
    """Dispara manualmente el rebuild del frontend en GitHub Pages."""
    result = await notify_content_change("manual-rebuild")
    if not result["enabled"]:
        raise HTTPException(status_code=400, detail=result["detail"])
    if not result["triggered"]:
        raise HTTPException(status_code=502, detail=result["detail"])
    return result
