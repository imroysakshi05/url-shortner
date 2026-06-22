from sqlalchemy.orm import Session

from app.crud.url import (
    create_url,
    get_by_short_code,
    increment_clicks,
)


def shorten_url_service(
    db: Session,
    original_url: str
):
    return create_url(
        db=db,
        original_url=original_url
    )


def redirect_url_service(
    db: Session,
    short_code: str
):
    url = get_by_short_code(
        db,
        short_code
    )

    if not url:
        return None

    increment_clicks(
        db,
        url
    )

    return url


def get_stats_service(
    db: Session,
    short_code: str
):
    return get_by_short_code(
        db,
        short_code
    )