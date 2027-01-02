"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatConfidence``."""

from typing import Literal, TypeAlias, cast

ThreatConfidence: TypeAlias = Literal[
    "VERY_HIGH",
    "HIGH",
    "MEDIUM",
    "LOW",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ThreatConfidence:
    return cast(ThreatConfidence, data)
