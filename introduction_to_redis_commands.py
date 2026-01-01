import os
import redis

import logging
from core import setup_logging

from typing import Any
from dotenv import load_dotenv

load_dotenv()
setup_logging()
log = logging.getLogger(__name__)


redis_connection = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=os.getenv("REDIS_PORT"),
    db=os.getenv("REDIS_BD"),
    password=os.getenv("REDIS_PASSWORD"),
)

# key and value
redis_connection.set("key_01", "value_01")
value: Any = redis_connection.get("key_01").decode("utf-8")

redis_connection.delete("key_01") # delete the key

log.info(f"{value}\n")


# hash
redis_connection.hset("my_hash", "name", "ndrsilva")
redis_connection.hset("my_hash", "age", 32)

name: str = redis_connection.hget("my_hash", "name")
age: int = redis_connection.hget("my_hash", "age")

redis_connection.hdel("my_hash", "name")  # deletes the name key from the hash

log.info(f"Name: {name}")
log.info(f"Age: {age}\n")


# exists
key_01: int = redis_connection.exists("key_01")
my_hash: int = redis_connection.exists("my_hash")
field_age_my_hash: bool = redis_connection.hexists("my_hash", "age")

log.info(f"Exists key_01: {key_01}")
log.info(f"Exists my_hash: {my_hash}")
log.info(f"Exists field age in my_hash: {field_age_my_hash}")

