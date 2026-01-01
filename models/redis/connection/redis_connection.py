import os

from redis import Redis
from dotenv import load_dotenv

load_dotenv()


class RedisConnectionHandle:
    def __init__(self) -> None:
        self.__host = os.getenv("REDIS_HOST")
        self.__port = os.getenv("REDIS_PORT")
        self.__db = os.getenv("REDIS_BD")
        self.__password = os.getenv("REDIS_PASSWORD")
        self.__connection = None

    
    def connect(self) -> Redis:
        self.__connection = Redis(
            host=self.__host,
            port=self.__port,
            db=self.__db,
            password=self.__password,
        )

        return self.__connection
