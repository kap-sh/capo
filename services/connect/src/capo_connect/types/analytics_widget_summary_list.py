"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_summary

AnalyticsWidgetSummaryList: TypeAlias = list[
    "capo_connect.types.analytics_widget_summary.AnalyticsWidgetSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsWidgetSummaryList) -> list:
    import capo_connect.types.analytics_widget_summary

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_widget_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> AnalyticsWidgetSummaryList:
    import capo_connect.types.analytics_widget_summary

    out: AnalyticsWidgetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_widget_summary.deserialize_json(item))
    return out
