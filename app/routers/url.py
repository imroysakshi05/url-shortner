from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)

from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

from app.db.dependencies import get_db

from app.schemas.url import (
    URLCreate,
    URLResponse,
)

from app.services.url_service import (
    shorten_url_service,
    redirect_url_service,
    get_stats_service,
)

router = APIRouter()


@router.post(
    "/shorten",
    response_model=URLResponse
)
def shorten_url(
    payload: URLCreate,
    db: Session = Depends(get_db)
):
    url = shorten_url_service(
        db=db,
        original_url=str(payload.original_url)
    )

    return {
        "short_url": f"http://localhost:8000/{url.short_code}"
    }


@router.get("/{short_code}")
def redirect_url(
    short_code: str,
    db: Session = Depends(get_db)
):
    url = redirect_url_service(
        db,
        short_code
    )

    if not url:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    return RedirectResponse(
        url=url.original_url
    )


@router.get("/stats/{short_code}")
def get_stats(
    short_code: str,
    db: Session = Depends(get_db)
):
    url = get_stats_service(
        db,
        short_code
    )

    if not url:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    return {
        "original_url": url.original_url,
        "short_code": url.short_code,
        "clicks": url.clicks,
        "created_at": url.created_at,
    }