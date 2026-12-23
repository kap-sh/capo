"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_search_criteria

AnalyticsDashboardSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_search_criteria.AnalyticsDashboardSearchCriteria"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardSearchCriteriaList) -> list:
    import capo_connect.types.analytics_dashboard_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_dashboard_search_criteria.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> AnalyticsDashboardSearchCriteriaList:
    import capo_connect.types.analytics_dashboard_search_criteria

    out: AnalyticsDashboardSearchCriteriaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_dashboard_search_criteria.deserialize_json(
                item
            )
        )
    return out
