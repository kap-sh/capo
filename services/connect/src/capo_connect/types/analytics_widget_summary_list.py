"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_summary

AnalyticsWidgetSummaryList: TypeAlias = list[
    "capo_connect.types.analytics_widget_summary.AnalyticsWidgetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsWidgetSummaryList:
    import capo_connect.types.analytics_widget_summary

    out: AnalyticsWidgetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_widget_summary._deserialize_json(item))
    return out
