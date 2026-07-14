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
    original_url: str,
    owner_id: int
):
    short_code = generate_short_code()

    while get_by_short_code(
        db,
        short_code
    ):
        short_code = generate_short_code()

    url = URL(
        original_url=original_url,
        short_code=short_code,
        owner_id=owner_id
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

def get_urls_by_owner(
    db: Session,
    owner_id: int,
):
    return (
        db.query(URL)
        .filter(URL.owner_id == owner_id)
        .all()
    )

def delete_url(
    db: Session,
    url: URL,
):
    db.delete(url)
    db.commit()


def update_url(
    db: Session,
    url: URL,
    original_url: str,
):
    url.original_url = original_url

    db.commit()
    db.refresh(url)

    return url

def get_all_urls(
    db: Session,
):
    return db.query(URL).all()