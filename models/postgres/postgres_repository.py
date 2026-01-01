from typing import Dict, Union


class PostgresRepository:
    def __init__(self) -> None:
        self.__data: Dict[str, int] = {
            "apple": 8.90,
            "orange": 6.79,
            "banana": 5.99,
        }

    def select_by_fruit(self, name: str) -> Union[Dict, None]:
        if name in self.__data:
            return self.__data[name]
        return None
