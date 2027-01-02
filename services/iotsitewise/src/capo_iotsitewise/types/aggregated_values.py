"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AggregatedValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.aggregated_value

AggregatedValues: TypeAlias = list[
    "capo_iotsitewise.types.aggregated_value.AggregatedValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregatedValues:
    import capo_iotsitewise.types.aggregated_value

    out: AggregatedValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.aggregated_value._deserialize_json(item))
    return out
