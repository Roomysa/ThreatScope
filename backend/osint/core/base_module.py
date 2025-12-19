from abc import ABC, abstractmethod
from datetime import datetime


class BaseOSINTModule(ABC):
    name: str = "Unnamed Module"
    category: str = "generic"
    author: str = "unknown"

    def __init__(self, target: str):
        self.target = target
        self.timestamp = datetime.utcnow().isoformat()

    def _base_result(self) -> dict:
        return {
            "module": self.name,
            "category": self.category,
            "target": self.target,
            "timestamp": self.timestamp,
            "success": False,
            "signals": [],
            "warnings": [],
            "errors": []
        }

    @abstractmethod
    def run(self) -> dict:
        """
        Must return signals, NOT conclusions.
        """
        raise NotImplementedError
