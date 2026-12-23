"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_metric

AnalyticsWidgetMetricList: TypeAlias = list[
    "capo_connect.types.analytics_widget_metric.AnalyticsWidgetMetric"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsWidgetMetricList) -> list:
    import capo_connect.types.analytics_widget_metric

    out: list = []
    for item in value:
        out.append(capo_connect.types.analytics_widget_metric.serialize_json(item))
    return out


def deserialize_json(data: list) -> AnalyticsWidgetMetricList:
    import capo_connect.types.analytics_widget_metric

    out: AnalyticsWidgetMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.analytics_widget_metric.deserialize_json(item))
    return out
