"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_metric

AnalyticsWidgetMetricList: TypeAlias = list[
    "capo_connect.types.analytics_widget_metric.AnalyticsWidgetMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetMetricList) -> list:
    import capo_connect.types.analytics_widget_metric

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_widget_metric._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalyticsWidgetMetricList:
    import capo_connect.types.analytics_widget_metric

    out: AnalyticsWidgetMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_widget_metric._deserialize_json(item))
    return out
