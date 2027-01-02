"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardWidgetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_widget

AnalyticsDashboardWidgetList: TypeAlias = list[
    "capo_connect.types.analytics_dashboard_widget.AnalyticsDashboardWidget"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDashboardWidgetList) -> list:
    import capo_connect.types.analytics_dashboard_widget

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_dashboard_widget._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalyticsDashboardWidgetList:
    import capo_connect.types.analytics_dashboard_widget

    out: AnalyticsDashboardWidgetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_dashboard_widget._deserialize_json(item)
        )
    return out
