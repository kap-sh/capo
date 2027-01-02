"""Generated from Smithy shape ``com.amazonaws.inspector2#CisCheckAggregationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_check_aggregation

CisCheckAggregationList: TypeAlias = list[
    "capo_inspector2.types.cis_check_aggregation.CisCheckAggregation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisCheckAggregationList:
    import capo_inspector2.types.cis_check_aggregation

    out: CisCheckAggregationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.cis_check_aggregation._deserialize_json(item))
    return out
