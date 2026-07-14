# from fastapi import APIRouter
# from fastapi import Depends
# from sqlalchemy.orm import Session

# from app.db.dependencies import get_db
# from app.core.dependencies import require_admin
# from app.models.url import URL
# from app.models.user import User

# router = APIRouter(
#     prefix="/admin",
#     tags=["Admin"],
# )

# @router.get("/stats")
# def admin_stats(
#     db: Session = Depends(get_db),
#     admin_user: User = Depends(require_admin),
# ):
#     total_users = db.query(User).count()
#     total_urls = db.query(URL).count()

#     return {
#         "total_users": total_users,
#         "total_urls": total_urls,
#     }



from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.core.dependencies import require_admin

from app.models.url import URL
from app.models.user import User

router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
)


@router.get("/stats")
def admin_stats(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    total_users = db.query(User).count()
    total_urls = db.query(URL).count()

    return {
        "total_users": total_users,
        "total_urls": total_urls,
    }


@router.get("/urls")
def admin_urls(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    urls = db.query(URL).all()

    return [
        {
            "id": url.id,
            "original_url": url.original_url,
            "short_code": url.short_code,
            "clicks": url.clicks,
            "owner_id": url.owner_id,
            "created_at": url.created_at,
        }
        for url in urls
    ]