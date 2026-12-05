
from typing import TypedDict, Literal, Optional


class RouterState(TypedDict):
    query: str

    complexity: Optional[
        Literal["SIMPLE", "MODERATE", "COMPLEX"]
    ]

    confidence: float

    reason: str

    selected_model: str

    selected_tier: str

    answer: str

    escalation_count: int
