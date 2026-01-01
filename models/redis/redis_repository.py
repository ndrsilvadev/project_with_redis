from typing import Any
from redis import Redis


class RedisRepository:
    def __init__(self, redis_conn: Redis) -> None:
        self.__redis_conn: Redis = redis_conn

    def insert(self, key: str, value: Any, expires: int = None) -> None:
        self.__redis_conn.set(key, value, expires)

    def get(self, key: str) -> Any:
        key_exists: int = self.__redis_conn.exists(key)

        if not key_exists:
            return f"{key} key not found."
        
        value: Any = self.__redis_conn.get(key)
        decoded_value: Any = self.__decode(value)
        
        return decoded_value

    def insert_hash(self, key: str, field: str, value: Any, expires: int = None) -> None:
        self.__redis_conn.hset(key, field, value)

        if expires:
            self.__redis_conn.expire(key, expires)

    def get_hash(self, key: str, field: str) -> Any:
        hash_exists: bool = self.__redis_conn.hexists(key, field)

        if not hash_exists:
            return f"The key '{key}' and '{field}' fields were not found."

        value: Any = self.__redis_conn.hget(key, field)
        decoded_value: Any = self.__decode(value)

        return decoded_value
        
    def __decode(self, value: Any) -> Any:
        return value.decode("utf-8")
