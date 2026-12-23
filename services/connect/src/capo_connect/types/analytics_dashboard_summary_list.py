"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_summary

AnalyticsDashboardSummaryList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_summary.AnalyticsDashboardSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardSummaryList) -> list:
    import capo_connect.types.analytics_dashboard_summary

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_dashboard_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> AnalyticsDashboardSummaryList:
    import capo_connect.types.analytics_dashboard_summary

    out: AnalyticsDashboardSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_dashboard_summary.deserialize_json(item)
        )
    return out
