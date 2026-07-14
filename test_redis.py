from app.db.redis import redis_client

redis_client.set(
    "test",
    "hello redis"
)

print(
    redis_client.get("test")
)