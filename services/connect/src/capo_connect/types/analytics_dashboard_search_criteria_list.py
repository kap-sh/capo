"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_search_criteria

AnalyticsDashboardSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_search_criteria.AnalyticsDashboardSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardSearchCriteriaList) -> list:
    import capo_connect.types.analytics_dashboard_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_dashboard_search_criteria._serialize_json(item)
        )
    return out
