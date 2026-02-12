import redis
import json
from typing import Optional, Any
from src.config import settings
import logging

logger = logging.getLogger(__name__)

class CacheService:
    def __init__(self):
        try:
            self.redis = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                decode_responses=True,
                socket_connect_timeout=2
            )
            # Test connection
            self.redis.ping()
            self.available = True
        except Exception as e:
            logger.error(f"Failed to connect to Redis: {e}")
            self.available = False

    def get(self, key: str) -> Optional[Any]:
        if not self.available:
            return None
        try:
            data = self.redis.get(key)
            if data:
                return json.loads(data)
            return None
        except Exception as e:
            logger.error(f"Error getting key {key} from Redis: {e}")
            return None

    def set(self, key: str, value: Any, ttl: int = None):
        if not self.available:
            return
        try:
            if ttl is None:
                ttl = settings.CACHE_TTL_SECONDS
            self.redis.set(key, json.dumps(value), ex=ttl)
        except Exception as e:
            logger.error(f"Error setting key {key} in Redis: {e}")

    def delete(self, key: str):
        if not self.available:
            return
        try:
            self.redis.delete(key)
        except Exception as e:
            logger.error(f"Error deleting key {key} from Redis: {e}")

cache_service = CacheService()
