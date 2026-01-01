from typing import Any

import logging
from core import setup_logging

from models.redis import RedisConnectionHandle
from models.redis import RedisRepository

from models.postgres import PostgresRepository

setup_logging()
log = logging.getLogger(__name__)


redis_conn = RedisConnectionHandle().connect()
redis_repository = RedisRepository(redis_conn)
postgres_repository = PostgresRepository()


def searching_redis(value: str) -> bool:
    log.info("# Searching in redis")
    result_of_redis: Any = redis_repository.get(value)

    if "key not found" not in result_of_redis :
        log.info(f"I found the price of the '{value}' redis.")
        log.info(f"{value}: {result_of_redis}")
        return True
    
    log.info(f"{result_of_redis}\n\n")
    return False

def searching_postgres(value: str) -> bool:
    log.info("# Searching in postgres")
    result_of_postgres: Any = postgres_repository.select_by_fruit(value)

    if result_of_postgres:
        log.info(f"I found the price of the '{value}' postgres.")
        log.info(f"{value}: {result_of_postgres}")

        redis_repository.insert(value, result_of_postgres, 10)
        return True
    return False


if __name__ == '__main__':

    fruit: str = "apple"
    searching_redis(fruit) or searching_postgres(fruit)
