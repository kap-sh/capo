"""Generated from Smithy shape ``com.amazonaws.iot#AggregationTypeValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.aggregation_type_value

AggregationTypeValues: TypeAlias = list[
    "capo_iot.types.aggregation_type_value.AggregationTypeValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregationTypeValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> AggregationTypeValues:
    return [item for item in data if item is not None]
