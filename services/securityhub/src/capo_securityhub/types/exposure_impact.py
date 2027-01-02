"""Generated from Smithy shape ``com.amazonaws.securityhub#ExposureImpact``."""

from typing import Literal, TypeAlias, cast

ExposureImpact: TypeAlias = Literal[
    "Reduces",
    "Resolves",
    "Unchanged",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ExposureImpact:
    return cast(ExposureImpact, data)
