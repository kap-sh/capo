"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_definition

AnalyticsDashboardDefinitionList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_definition.AnalyticsDashboardDefinition"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardDefinitionList) -> list:
    import capo_connect.types.analytics_dashboard_definition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_dashboard_definition.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> AnalyticsDashboardDefinitionList:
    import capo_connect.types.analytics_dashboard_definition

    out: AnalyticsDashboardDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_dashboard_definition.deserialize_json(item)
        )
    return out
