"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_metric_expression_components_list
    import capo_connect.types.analytics_segment_id
    import capo_connect.types.metric_alias
    import capo_connect.types.metric_expression
    import capo_connect.types.metric_filters_v2_list
    import capo_connect.types.metric_id
    import capo_connect.types.metric_threshold_list


class AnalyticsMetricDefinition(TypedDict, closed=True):
    metric_id: NotRequired["capo_connect.types.metric_id.MetricId"]
    """<p>The identifier of the metric.</p>"""
    metric_expression: NotRequired[
        "capo_connect.types.metric_expression.MetricExpression"
    ]
    """<p>A metric expression that combines the metrics in <code>MetricExpressionComponents</code>, for example <code>PERCENTAGE(m0, m1)</code>.</p>"""
    metric_expression_components: NotRequired[
        "capo_connect.types.analytics_metric_expression_components_list.AnalyticsMetricExpressionComponentsList"
    ]
    """<p>The metrics that are used in the expression.</p>"""
    segment_id: NotRequired[
        "capo_connect.types.analytics_segment_id.AnalyticsSegmentId"
    ]
    """<p>The data segment that the metric reads.</p>"""
    alias: NotRequired["capo_connect.types.metric_alias.MetricAlias"]
    """<p>The alias of the metric.</p>"""
    metric_filters: NotRequired[
        "capo_connect.types.metric_filters_v2_list.MetricFiltersV2List"
    ]
    """<p>The filters of the metric.</p>"""
    thresholds: NotRequired[
        "capo_connect.types.metric_threshold_list.MetricThresholdList"
    ]
    """<p>The thresholds of the metric.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricDefinition) -> dict:
    out: dict = {}
    if "metric_id" in value:
        out["MetricId"] = value["metric_id"]
    if "metric_expression" in value:
        out["MetricExpression"] = value["metric_expression"]
    if "metric_expression_components" in value:
        import capo_connect.types.analytics_metric_expression_components_list

        out["MetricExpressionComponents"] = (
            capo_connect.types.analytics_metric_expression_components_list._serialize_json(
                value["metric_expression_components"]
            )
        )
    if "segment_id" in value:
        out["SegmentId"] = value["segment_id"]
    if "alias" in value:
        out["Alias"] = value["alias"]
    if "metric_filters" in value:
        import capo_connect.types.metric_filters_v2_list

        out["MetricFilters"] = (
            capo_connect.types.metric_filters_v2_list._serialize_json(
                value["metric_filters"]
            )
        )
    if "thresholds" in value:
        import capo_connect.types.metric_threshold_list

        out["Thresholds"] = capo_connect.types.metric_threshold_list._serialize_json(
            value["thresholds"]
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsMetricDefinition:
    out: AnalyticsMetricDefinition = {}  # type: ignore[typeddict-item]
    if data.get("MetricId") is not None:
        out["metric_id"] = data["MetricId"]
    if data.get("MetricExpression") is not None:
        out["metric_expression"] = data["MetricExpression"]
    if data.get("MetricExpressionComponents") is not None:
        import capo_connect.types.analytics_metric_expression_components_list

        out["metric_expression_components"] = (
            capo_connect.types.analytics_metric_expression_components_list._deserialize_json(
                data["MetricExpressionComponents"]
            )
        )
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    if data.get("MetricFilters") is not None:
        import capo_connect.types.metric_filters_v2_list

        out["metric_filters"] = (
            capo_connect.types.metric_filters_v2_list._deserialize_json(
                data["MetricFilters"]
            )
        )
    if data.get("Thresholds") is not None:
        import capo_connect.types.metric_threshold_list

        out["thresholds"] = capo_connect.types.metric_threshold_list._deserialize_json(
            data["Thresholds"]
        )
    return out
