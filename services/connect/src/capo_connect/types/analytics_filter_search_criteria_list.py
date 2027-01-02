"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsFilterSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_search_criteria

AnalyticsFilterSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsFilterSearchCriteriaList) -> list:
    import capo_connect.types.analytics_filter_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_filter_search_criteria._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AnalyticsFilterSearchCriteriaList:
    import capo_connect.types.analytics_filter_search_criteria

    out: AnalyticsFilterSearchCriteriaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_filter_search_criteria._deserialize_json(item)
        )
    return out
