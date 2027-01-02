"""Generated from Smithy shape ``com.amazonaws.notifications#SampleAggregationDimensionValues``."""

from typing import TypeAlias

SampleAggregationDimensionValues: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SampleAggregationDimensionValues:
    return [item for item in data if item is not None]
