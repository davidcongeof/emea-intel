"""Abstract base class for data collectors."""

from abc import ABC, abstractmethod
from typing import Generator


class BaseCollector(ABC):
    @abstractmethod
    def collect(self, query: str, **kwargs) -> Generator[dict, None, None]:
        """Yield article/signal dicts matching the query."""
        ...

    @abstractmethod
    def health_check(self) -> bool:
        """Return True if data source is reachable."""
        ...

    @property
    @abstractmethod
    def name(self) -> str:
        """Collector identifier."""
        ...
