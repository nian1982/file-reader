from abc import ABC, abstractmethod
from typing import Iterable, Any


class DatabaseAdapter(ABC):

    @abstractmethod
    def connect(self) -> None:
        pass


    @abstractmethod
    def close(self) -> None:
        pass


    @abstractmethod
    def execute_ddl(self, query: str) -> None:
        pass


    @abstractmethod
    def execute_dml(
        self,
        query: str,
        params: tuple | None = None
    ) -> int:
        pass


    @abstractmethod
    def execute_many(
        self,
        query: str,
        params: Iterable[tuple],
        batch_size: int = 1000
    ) -> int:
        pass


    @abstractmethod
    def execute_select(
        self,
        query: str,
        params: tuple | None = None
    ) -> list[tuple]:
        pass


    @abstractmethod
    def commit(self) -> None:
        pass


    @abstractmethod
    def rollback(self) -> None:
        pass
