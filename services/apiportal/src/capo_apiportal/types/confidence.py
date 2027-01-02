"""Generated from Smithy shape ``com.amazonaws.apiportal#Confidence``."""

from typing import Literal, TypeAlias, cast

"""Confidence tier of a detection."""
Confidence: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Confidence:
    return cast(Confidence, data)
