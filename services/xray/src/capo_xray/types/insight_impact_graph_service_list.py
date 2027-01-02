"""Generated from Smithy shape ``com.amazonaws.xray#InsightImpactGraphServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.insight_impact_graph_service

InsightImpactGraphServiceList: TypeAlias = list[
    "capo_xray.types.insight_impact_graph_service.InsightImpactGraphService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightImpactGraphServiceList:
    import capo_xray.types.insight_impact_graph_service

    out: InsightImpactGraphServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.insight_impact_graph_service._deserialize_json(item))
    return out
