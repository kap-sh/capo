"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetGroupingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_grouping

AnalyticsWidgetGroupingList: TypeAlias = list[
    "capo_connect.types.analytics_widget_grouping.AnalyticsWidgetGrouping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetGroupingList) -> list:
    import capo_connect.types.analytics_widget_grouping

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_widget_grouping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalyticsWidgetGroupingList:
    import capo_connect.types.analytics_widget_grouping

    out: AnalyticsWidgetGroupingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_widget_grouping._deserialize_json(item))
    return out
