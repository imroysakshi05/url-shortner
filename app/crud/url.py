from sqlalchemy.orm import Session

from app.models.url import URL
from app.services.shortener import generate_short_code


def get_by_short_code(
    db: Session,
    short_code: str
):
    return (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )


def create_url(
    db: Session,
    original_url: str
):
    short_code = generate_short_code()

    while get_by_short_code(
        db,
        short_code
    ):
        short_code = generate_short_code()

    url = URL(
        original_url=original_url,
        short_code=short_code
    )

    db.add(url)
    db.commit()
    db.refresh(url)

    return url


def increment_clicks(
    db: Session,
    url: URL
):
    url.clicks += 1

    db.commit()

    db.refresh(url)

    return url