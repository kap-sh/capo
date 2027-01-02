"""Generated from Smithy shape ``com.amazonaws.datazone#AggregationOutputItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.aggregation_output_item

AggregationOutputItems: TypeAlias = list[
    "capo_datazone.types.aggregation_output_item.AggregationOutputItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregationOutputItems:
    import capo_datazone.types.aggregation_output_item

    out: AggregationOutputItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.aggregation_output_item._deserialize_json(item))
    return out
