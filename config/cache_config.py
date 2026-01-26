from flask_caching import Cache
import os

# Create a global cache instance
cache = Cache()

def init_cache(app):
    config = {
        "CACHE_TYPE": "RedisCache",
        "CACHE_REDIS_HOST": os.getenv("REDIS_HOST", "localhost"),
        "CACHE_REDIS_PORT": os.getenv("REDIS_PORT", 6379),
        "CACHE_DEFAULT_TIMEOUT": 300
    }
    app.config.from_mapping(config)
    cache.init_app(app)
    return cache
