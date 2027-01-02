"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricExpressionComponentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_metric_expression_component

AnalyticsMetricExpressionComponentsList: TypeAlias = list[
    "capo_connect.types.analytics_metric_expression_component.AnalyticsMetricExpressionComponent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricExpressionComponentsList) -> list:
    import capo_connect.types.analytics_metric_expression_component

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.analytics_metric_expression_component._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AnalyticsMetricExpressionComponentsList:
    import capo_connect.types.analytics_metric_expression_component

    out: AnalyticsMetricExpressionComponentsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_metric_expression_component._deserialize_json(
                item
            )
        )
    return out
