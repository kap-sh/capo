"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsMetricExpressionComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_segment_id
    import capo_connect.types.boolean
    import capo_connect.types.metric_alias
    import capo_connect.types.metric_filters_v2_list
    import capo_connect.types.metric_id
    import capo_connect.types.metric_threshold_list


class AnalyticsMetricExpressionComponent(TypedDict, closed=True):
    metric_id: NotRequired["capo_connect.types.metric_id.MetricId"]
    """<p>The identifier of the metric.</p>"""
    segment_id: NotRequired[
        "capo_connect.types.analytics_segment_id.AnalyticsSegmentId"
    ]
    """<p>The data segment that the metric reads.</p>"""
    alias: NotRequired["capo_connect.types.metric_alias.MetricAlias"]
    """<p>The alias that is used for the metric in the expression.</p>"""
    thresholds: NotRequired[
        "capo_connect.types.metric_threshold_list.MetricThresholdList"
    ]
    """<p>The thresholds of the metric.</p>"""
    metric_filters: NotRequired[
        "capo_connect.types.metric_filters_v2_list.MetricFiltersV2List"
    ]
    """<p>The filters of the metric.</p>"""
    drop_last_grouping: NotRequired["capo_connect.types.boolean.Boolean"]
    """<p>Specifies whether to drop the last grouping for this component.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMetricExpressionComponent) -> dict:
    out: dict = {}
    if "metric_id" in value:
        out["MetricId"] = value["metric_id"]
    if "segment_id" in value:
        out["SegmentId"] = value["segment_id"]
    if "alias" in value:
        out["Alias"] = value["alias"]
    if "thresholds" in value:
        import capo_connect.types.metric_threshold_list

        out["Thresholds"] = capo_connect.types.metric_threshold_list._serialize_json(
            value["thresholds"]
        )
    if "metric_filters" in value:
        import capo_connect.types.metric_filters_v2_list

        out["MetricFilters"] = (
            capo_connect.types.metric_filters_v2_list._serialize_json(
                value["metric_filters"]
            )
        )
    if "drop_last_grouping" in value:
        out["DropLastGrouping"] = value["drop_last_grouping"]
    return out


def _deserialize_json(data: dict) -> AnalyticsMetricExpressionComponent:
    out: AnalyticsMetricExpressionComponent = {}  # type: ignore[typeddict-item]
    if data.get("MetricId") is not None:
        out["metric_id"] = data["MetricId"]
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    if data.get("Alias") is not None:
        out["alias"] = data["Alias"]
    if data.get("Thresholds") is not None:
        import capo_connect.types.metric_threshold_list

        out["thresholds"] = capo_connect.types.metric_threshold_list._deserialize_json(
            data["Thresholds"]
        )
    if data.get("MetricFilters") is not None:
        import capo_connect.types.metric_filters_v2_list

        out["metric_filters"] = (
            capo_connect.types.metric_filters_v2_list._deserialize_json(
                data["MetricFilters"]
            )
        )
    if data.get("DropLastGrouping") is not None:
        out["drop_last_grouping"] = data["DropLastGrouping"]
    return out
