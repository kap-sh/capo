"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_definition

AnalyticsDashboardDefinitionList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_definition.AnalyticsDashboardDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsDashboardDefinitionList:
    import capo_connect.types.analytics_dashboard_definition

    out: AnalyticsDashboardDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_dashboard_definition._deserialize_json(item)
        )
    return out
