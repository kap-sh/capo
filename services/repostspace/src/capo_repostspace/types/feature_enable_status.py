"""Generated from Smithy shape ``com.amazonaws.repostspace#FeatureEnableStatus``."""

from typing import Literal, TypeAlias, cast

FeatureEnableStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "NOT_ALLOWED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FeatureEnableStatus:
    return cast(FeatureEnableStatus, data)
