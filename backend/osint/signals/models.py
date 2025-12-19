from dataclasses import dataclass
from typing import Optional


@dataclass
class Signal:
    signal_type: str
    source: str
    weight: float
    reliability: float
    freshness: float
    explanation: str
    related_entity: Optional[str] = None
