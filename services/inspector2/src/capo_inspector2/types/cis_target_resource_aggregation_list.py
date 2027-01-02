"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTargetResourceAggregationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_target_resource_aggregation

CisTargetResourceAggregationList: TypeAlias = list[
    "capo_inspector2.types.cis_target_resource_aggregation.CisTargetResourceAggregation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisTargetResourceAggregationList:
    import capo_inspector2.types.cis_target_resource_aggregation

    out: CisTargetResourceAggregationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.cis_target_resource_aggregation._deserialize_json(
                item
            )
        )
    return out
