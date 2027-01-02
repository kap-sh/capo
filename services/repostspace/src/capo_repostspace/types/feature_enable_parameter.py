"""Generated from Smithy shape ``com.amazonaws.repostspace#FeatureEnableParameter``."""

from typing import Literal, TypeAlias

FeatureEnableParameter: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeatureEnableParameter) -> str:
    return value
