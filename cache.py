import os
import json
import redis
from redis.exceptions import RedisError

redis_client = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://redis:6379/0"),
    decode_responses=True
)


def get_cache(key):
    try:
        value = redis_client.get(key)
        return json.loads(value) if value else None
    except (RedisError, ValueError):
        return None


def set_cache(key, value, ttl=60):
    try:
        redis_client.setex(
            key,
            ttl,
            json.dumps(value, ensure_ascii=False)
        )
    except RedisError:
        pass


def delete_cache(key):
    try:
        redis_client.delete(key)
    except RedisError:
        pass