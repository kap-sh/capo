"""Generated from Smithy shape ``com.amazonaws.iotwireless#SummaryMetricQueryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.aggregation_period
    import capo_iot_wireless.types.dimensions
    import capo_iot_wireless.types.metric_name
    import capo_iot_wireless.types.metric_query_end_timestamp
    import capo_iot_wireless.types.metric_query_error
    import capo_iot_wireless.types.metric_query_id
    import capo_iot_wireless.types.metric_query_start_timestamp
    import capo_iot_wireless.types.metric_query_status
    import capo_iot_wireless.types.metric_query_timestamps
    import capo_iot_wireless.types.metric_query_values
    import capo_iot_wireless.types.metric_unit


class SummaryMetricQueryResult(TypedDict, closed=True):
    query_id: NotRequired["capo_iot_wireless.types.metric_query_id.MetricQueryId"]
    """<p>The ID of the summary metric results query operation.</p>"""
    query_status: NotRequired[
        "capo_iot_wireless.types.metric_query_status.MetricQueryStatus"
    ]
    """<p>The status of the summary metric query result.</p>"""
    error: NotRequired["capo_iot_wireless.types.metric_query_error.MetricQueryError"]
    """<p>The error message for the summary metric query result.</p>"""
    metric_name: NotRequired["capo_iot_wireless.types.metric_name.MetricName"]
    """<p>The name of the summary metric query result.</p>"""
    dimensions: NotRequired["capo_iot_wireless.types.dimensions.Dimensions"]
    """<p>The dimensions of the metric.</p>"""
    aggregation_period: NotRequired[
        "capo_iot_wireless.types.aggregation_period.AggregationPeriod"
    ]
    """<p>The aggregation period of the metric.</p>"""
    start_timestamp: NotRequired[
        "capo_iot_wireless.types.metric_query_start_timestamp.MetricQueryStartTimestamp"
    ]
    """<p>The start timestamp for the summary metric query.</p>"""
    end_timestamp: NotRequired[
        "capo_iot_wireless.types.metric_query_end_timestamp.MetricQueryEndTimestamp"
    ]
    """<p>The end timestamp for the summary metric query.</p>"""
    timestamps: NotRequired[
        "capo_iot_wireless.types.metric_query_timestamps.MetricQueryTimestamps"
    ]
    """<p>The timestamp of each aggregation result.</p>"""
    values: NotRequired["capo_iot_wireless.types.metric_query_values.MetricQueryValues"]
    """<p>The list of aggregated summary metric query results.</p>"""
    unit: NotRequired["capo_iot_wireless.types.metric_unit.MetricUnit"]
    """<p>The units of measurement to be used for interpreting the aggregation result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SummaryMetricQueryResult:
    out: SummaryMetricQueryResult = {}  # type: ignore[typeddict-item]
    if data.get("QueryId") is not None:
        out["query_id"] = data["QueryId"]
    if data.get("QueryStatus") is not None:
        import capo_iot_wireless.types.metric_query_status

        out["query_status"] = (
            capo_iot_wireless.types.metric_query_status._deserialize_json(
                data["QueryStatus"]
            )
        )
    if data.get("Error") is not None:
        out["error"] = data["Error"]
    if data.get("MetricName") is not None:
        import capo_iot_wireless.types.metric_name

        out["metric_name"] = capo_iot_wireless.types.metric_name._deserialize_json(
            data["MetricName"]
        )
    if data.get("Dimensions") is not None:
        import capo_iot_wireless.types.dimensions

        out["dimensions"] = capo_iot_wireless.types.dimensions._deserialize_json(
            data["Dimensions"]
        )
    if data.get("AggregationPeriod") is not None:
        import capo_iot_wireless.types.aggregation_period

        out["aggregation_period"] = (
            capo_iot_wireless.types.aggregation_period._deserialize_json(
                data["AggregationPeriod"]
            )
        )
    if data.get("StartTimestamp") is not None:
        import capo_iot_wireless.types.metric_query_start_timestamp

        out["start_timestamp"] = (
            capo_iot_wireless.types.metric_query_start_timestamp._deserialize_json(
                data["StartTimestamp"]
            )
        )
    if data.get("EndTimestamp") is not None:
        import capo_iot_wireless.types.metric_query_end_timestamp

        out["end_timestamp"] = (
            capo_iot_wireless.types.metric_query_end_timestamp._deserialize_json(
                data["EndTimestamp"]
            )
        )
    if data.get("Timestamps") is not None:
        import capo_iot_wireless.types.metric_query_timestamps

        out["timestamps"] = (
            capo_iot_wireless.types.metric_query_timestamps._deserialize_json(
                data["Timestamps"]
            )
        )
    if data.get("Values") is not None:
        import capo_iot_wireless.types.metric_query_values

        out["values"] = capo_iot_wireless.types.metric_query_values._deserialize_json(
            data["Values"]
        )
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    return out
