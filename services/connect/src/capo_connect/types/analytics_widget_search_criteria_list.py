"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_search_criteria

AnalyticsWidgetSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.analytics_widget_search_criteria.AnalyticsWidgetSearchCriteria"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsWidgetSearchCriteriaList) -> list:
    import capo_connect.types.analytics_widget_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_widget_search_criteria.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> AnalyticsWidgetSearchCriteriaList:
    import capo_connect.types.analytics_widget_search_criteria

    out: AnalyticsWidgetSearchCriteriaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_widget_search_criteria.deserialize_json(item)
        )
    return out
