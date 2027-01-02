"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_search_criteria

AnalyticsWidgetSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.analytics_widget_search_criteria.AnalyticsWidgetSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetSearchCriteriaList) -> list:
    import capo_connect.types.analytics_widget_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_widget_search_criteria._serialize_json(item)
        )
    return out
