from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.url import URLListResponse


from app.db.dependencies import get_db

from app.schemas.url import (
    URLCreate,
    URLResponse,
    URLUpdate
)

from app.services.url_service import (
    shorten_url_service,
    redirect_url_service,
    get_stats_service,
    get_my_urls_service,
    delete_url_service,
    update_url_service

)


router = APIRouter()


@router.post(
    "/shorten",
    response_model=URLResponse
)
def shorten_url(
    payload: URLCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    url = shorten_url_service(
        db=db,
        original_url=str(payload.original_url),
        owner_id=current_user.id,
    )

    return {
        "short_url": f"http://localhost:8000/{url.short_code}"
    }


@router.get(
    "/my-urls",
    response_model=list[URLListResponse],
)
def my_urls(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_my_urls_service(
        db,
        current_user.id,
    )


@router.put("/{short_code}")
def update_url_endpoint(
    short_code: str,
    payload: URLUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        url = update_url_service(
            db=db,
            short_code=short_code,
            owner_id=current_user.id,
            original_url=str(payload.original_url),
        )

        if not url:
            raise HTTPException(
                status_code=404,
                detail="URL not found",
            )

        return {
            "message": "URL updated successfully",
            "short_code": url.short_code,
            "original_url": url.original_url,
        }

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Not allowed",
        )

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

@router.delete(
    "/{short_code}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_url_endpoint(
    short_code: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        result = delete_url_service(
            db,
            short_code,
            current_user.id,
        )

        if not result:
            raise HTTPException(
                status_code=404,
                detail="URL not found",
            )

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Not allowed",
        )