"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_definition

AnalyticsWidgetDefinitionList: TypeAlias = list[
    "capo_connect.types.analytics_widget_definition.AnalyticsWidgetDefinition"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsWidgetDefinitionList) -> list:
    import capo_connect.types.analytics_widget_definition

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_widget_definition.serialize_json(item))
    return out


def deserialize_json(data: list) -> AnalyticsWidgetDefinitionList:
    import capo_connect.types.analytics_widget_definition

    out: AnalyticsWidgetDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_widget_definition.deserialize_json(item)
        )
    return out
