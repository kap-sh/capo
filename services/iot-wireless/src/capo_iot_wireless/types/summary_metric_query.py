"""Generated from Smithy shape ``com.amazonaws.iotwireless#SummaryMetricQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.aggregation_period
    import capo_iot_wireless.types.dimensions
    import capo_iot_wireless.types.metric_name
    import capo_iot_wireless.types.metric_query_end_timestamp
    import capo_iot_wireless.types.metric_query_id
    import capo_iot_wireless.types.metric_query_start_timestamp


class SummaryMetricQuery(TypedDict, closed=True):
    query_id: NotRequired["capo_iot_wireless.types.metric_query_id.MetricQueryId"]
    """<p>The id of the summary metric query.</p>"""
    metric_name: NotRequired["capo_iot_wireless.types.metric_name.MetricName"]
    """<p>The name of the metric.</p>"""
    dimensions: NotRequired["capo_iot_wireless.types.dimensions.Dimensions"]
    """<p>The dimensions of the summary metric.</p>"""
    aggregation_period: NotRequired[
        "capo_iot_wireless.types.aggregation_period.AggregationPeriod"
    ]
    """<p>The aggregation period of the summary metric.</p>"""
    start_timestamp: NotRequired[
        "capo_iot_wireless.types.metric_query_start_timestamp.MetricQueryStartTimestamp"
    ]
    """<p>The start timestamp for the summary metric query.</p>"""
    end_timestamp: NotRequired[
        "capo_iot_wireless.types.metric_query_end_timestamp.MetricQueryEndTimestamp"
    ]
    """<p>The end timestamp for the summary metric query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SummaryMetricQuery) -> dict:
    out: dict = {}
    if "query_id" in value:
        out["QueryId"] = value["query_id"]
    if "metric_name" in value:
        import capo_iot_wireless.types.metric_name

        out["MetricName"] = capo_iot_wireless.types.metric_name._serialize_json(
            value["metric_name"]
        )
    if "dimensions" in value:
        import capo_iot_wireless.types.dimensions

        out["Dimensions"] = capo_iot_wireless.types.dimensions._serialize_json(
            value["dimensions"]
        )
    if "aggregation_period" in value:
        import capo_iot_wireless.types.aggregation_period

        out["AggregationPeriod"] = (
            capo_iot_wireless.types.aggregation_period._serialize_json(
                value["aggregation_period"]
            )
        )
    if "start_timestamp" in value:
        import capo_iot_wireless.types.metric_query_start_timestamp

        out["StartTimestamp"] = (
            capo_iot_wireless.types.metric_query_start_timestamp._serialize_json(
                value["start_timestamp"]
            )
        )
    if "end_timestamp" in value:
        import capo_iot_wireless.types.metric_query_end_timestamp

        out["EndTimestamp"] = (
            capo_iot_wireless.types.metric_query_end_timestamp._serialize_json(
                value["end_timestamp"]
            )
        )
    return out
