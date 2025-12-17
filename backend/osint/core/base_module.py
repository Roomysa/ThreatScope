from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseOSINTModule(ABC):
    """
    Abstract base class for all OSINT modules.
    """

    name: str = "Base Module"
    category: str = "generic"
    author: str = "unknown"
    confidence: str = "low"

    def __init__(self, target: str):
        self.target = target

    @abstractmethod
    def run(self) -> Dict[str, Any]:
        pass

    def _base_result(self) -> Dict[str, Any]:
        return {
            "module": self.name,
            "category": self.category,
            "target": self.target,
            "success": False,
            "data": None,
            "error": None,
            "confidence": self.confidence
        }
