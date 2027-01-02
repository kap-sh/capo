"""Generated from Smithy shape ``com.amazonaws.ebs#ChecksumAggregationMethod``."""

from typing import Literal, TypeAlias

ChecksumAggregationMethod: TypeAlias = Literal["LINEAR",]


# --- restJson1 ser/de ---
def _serialize_json(value: ChecksumAggregationMethod) -> str:
    return value
