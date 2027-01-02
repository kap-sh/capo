"""Generated from Smithy shape ``com.amazonaws.datazone#AggregationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.aggregation_list_item

AggregationList: TypeAlias = list[
    "capo_datazone.types.aggregation_list_item.AggregationListItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregationList) -> list:
    import capo_datazone.types.aggregation_list_item

    out: list = []
    for item in value:
        out.append(capo_datazone.types.aggregation_list_item._serialize_json(item))
    return out
