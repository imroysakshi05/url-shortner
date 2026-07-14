from sqlalchemy.orm import Session

from app.crud.url import (
    create_url,
    get_by_short_code,
    increment_clicks,
    get_urls_by_owner,
    delete_url,
    update_url,
    get_all_urls,
)
from app.db.redis import redis_client

def shorten_url_service(
    db: Session,
    original_url: str,
    owner_id: int,
):
    return create_url(
        db=db,
        original_url=original_url,
        owner_id=owner_id,
    )


# def redirect_url_service(
#     db: Session,
#     short_code: str,
# ):
#     url = get_by_short_code(
#         db,
#         short_code,
#     )

#     if not url:
#         return None

#     increment_clicks(
#         db,
#         url,
#     )

#     return url


def redirect_url_service(
    db: Session,
    short_code: str,
):
    cache_key = f"url:{short_code}"

    cached = redis_client.get(
        cache_key
    )

    if cached:
        print(
            f"Redis HIT: {short_code}"
        )

    url = get_by_short_code(
        db,
        short_code,
    )

    if not url:
        return None

    if not cached:
        print(
            f"Redis MISS: {short_code}"
        )

        redis_client.set(
            cache_key,
            url.original_url,
            ex=3600,
        )

    increment_clicks(
        db,
        url,
    )

    return url


def get_stats_service(
    db: Session,
    short_code: str,
):
    return get_by_short_code(
        db,
        short_code,
    )


def get_my_urls_service(
    db: Session,
    owner_id: int,
):
    return get_urls_by_owner(
        db,
        owner_id,
    )


def delete_url_service(
    db: Session,
    short_code: str,
    owner_id: int,
):
    url = get_by_short_code(
        db,
        short_code,
    )

    if not url:
        return None

    if url.owner_id != owner_id:
        raise PermissionError()


    redis_client.delete(
    f"url:{short_code}"
)

    delete_url(
        db,
        url,
    )

    return True


def update_url_service(
    db: Session,
    short_code: str,
    owner_id: int,
    original_url: str,
):
    url = get_by_short_code(
        db,
        short_code,
    )

    if not url:
        return None

    if url.owner_id != owner_id:
        raise PermissionError()

    # return update_url(
    #     db,
    #     url,
    #     original_url,
    # )

    updated_url = update_url(
    db,
    url,
    original_url,
    )

    redis_client.set(
        f"url:{short_code}",
        updated_url.original_url,
        ex=3600,
    )

    return updated_url


def get_all_urls_service(
    db: Session,
):
    return get_all_urls(
        db,
    )