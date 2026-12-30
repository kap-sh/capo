"""Generated from Smithy shape ``com.amazonaws.datazone#AggregationOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.aggregation_output

AggregationOutputList: TypeAlias = list[
    "capo_datazone.types.aggregation_output.AggregationOutput"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AggregationOutputList:
    import capo_datazone.types.aggregation_output

    out: AggregationOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.aggregation_output.deserialize_json(item))
    return out
