from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class BuyUpConfig:
    economy: float = 0.05
    flex: float = 0.08
    premium: float = 0.12
    business: float = 0.20

@dataclass(frozen=True)
class FloorConfig:
    economy: float = 75.0
    flex: float = 120.0
    premium: float = 200.0
    business: float = 350.0
