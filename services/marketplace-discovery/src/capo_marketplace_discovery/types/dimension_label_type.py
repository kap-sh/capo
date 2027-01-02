"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DimensionLabelType``."""

from typing import Literal, TypeAlias, cast

DimensionLabelType: TypeAlias = Literal[
    "Region",
    "SagemakerOption",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DimensionLabelType:
    return cast(DimensionLabelType, data)
