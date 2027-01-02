"""Generated from Smithy shape ``com.amazonaws.inspector2#AggregationResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.aggregation_response

AggregationResponseList: TypeAlias = list[
    "capo_inspector2.types.aggregation_response.AggregationResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregationResponseList:
    import capo_inspector2.types.aggregation_response

    out: AggregationResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.aggregation_response._deserialize_json(item))
    return out
