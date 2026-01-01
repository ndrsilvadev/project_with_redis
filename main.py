import logging
from core import setup_logging

from redis import Redis
from typing import Any

from models.redis import RedisConnectionHandle
from models.redis import RedisRepository

setup_logging()
log = logging.getLogger(__name__)


# instances
redis_conn: Redis = RedisConnectionHandle().connect()
redis_repository: RedisRepository = RedisRepository(redis_conn)


### key and value
redis_repository.insert("name", "André Silva")
dict_value: Any = redis_repository.get("name")

log.info(f"{dict_value}\n")

# with expiration
# redis_repository.insert("expires", "wiht expiration", 15)
with_expiration: Any = redis_repository.get("expires")

log.info(f"{with_expiration}\n")


### hash
redis_repository.insert_hash("pessoa", "age", 32)
hash_value: Any = redis_repository.get_hash("pessoa", "age")

log.info(f"{hash_value}\n")

# hash with expiration
# redis_repository.insert_hash("hash-with-expiration", "lastname", "silva", 15)
hash_with_expiration: Any = redis_repository.get_hash("hash-with-expiration", "lastname")

log.info(f"{hash_with_expiration}\n")
