from sqlalchemy.orm import Session

from app.crud.url import (
    create_url,
    get_by_short_code,
)


def shorten_url_service(
    db: Session,
    original_url: str
):
    return create_url(
        db=db,
        original_url=original_url
    )


def get_url_service(
    db: Session,
    short_code: str
):
    return get_by_short_code(
        db,
        short_code
    )