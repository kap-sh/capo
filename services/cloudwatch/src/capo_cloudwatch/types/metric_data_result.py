"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.datapoint_values
    import capo_cloudwatch.types.metric_data_result_messages
    import capo_cloudwatch.types.metric_id
    import capo_cloudwatch.types.metric_label
    import capo_cloudwatch.types.status_code
    import capo_cloudwatch.types.timestamps


class MetricDataResult(TypedDict, closed=True):
    id: NotRequired["capo_cloudwatch.types.metric_id.MetricId"]
    """<p>The short name you specified to represent this metric.</p>"""
    label: NotRequired["capo_cloudwatch.types.metric_label.MetricLabel"]
    """<p>The human-readable label associated with the data.</p>"""
    timestamps: NotRequired["capo_cloudwatch.types.timestamps.Timestamps"]
    """<p>The timestamps for the data points, formatted in Unix timestamp format. The number of timestamps always matches the number of values and the value for Timestamps[x] is Values[x].</p>"""
    values: NotRequired["capo_cloudwatch.types.datapoint_values.DatapointValues"]
    """<p>The data points for the metric corresponding to <code>Timestamps</code>. The number of values always matches the number of timestamps and the timestamp for Values[x] is Timestamps[x].</p>"""
    status_code: NotRequired["capo_cloudwatch.types.status_code.StatusCode"]
    """<p>The status of the returned data. <code>Complete</code> indicates that all data points in the requested time range were returned. <code>PartialData</code> means that an incomplete set of data points were returned. You can use the <code>NextToken</code> value that was returned and repeat your request to get more data points. <code>NextToken</code> is not returned if you are performing a math expression. <code>InternalError</code> indicates that an error occurred. Retry your request using <code>NextToken</code>, if present.</p>"""
    messages: NotRequired[
        "capo_cloudwatch.types.metric_data_result_messages.MetricDataResultMessages"
    ]
    """<p>A list of messages with additional information about the data returned.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MetricDataResult:
    out: MetricDataResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Timestamps") is not None:
        import capo_cloudwatch.types.timestamps

        out["timestamps"] = capo_cloudwatch.types.timestamps._deserialize_aws_json_1_0(
            data["Timestamps"]
        )
    if data.get("Values") is not None:
        import capo_cloudwatch.types.datapoint_values

        out["values"] = (
            capo_cloudwatch.types.datapoint_values._deserialize_aws_json_1_0(
                data["Values"]
            )
        )
    if data.get("StatusCode") is not None:
        import capo_cloudwatch.types.status_code

        out["status_code"] = (
            capo_cloudwatch.types.status_code._deserialize_aws_json_1_0(
                data["StatusCode"]
            )
        )
    if data.get("Messages") is not None:
        import capo_cloudwatch.types.metric_data_result_messages

        out["messages"] = (
            capo_cloudwatch.types.metric_data_result_messages._deserialize_aws_json_1_0(
                data["Messages"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricDataResult:
    out: MetricDataResult = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_label = el.find("Label")
    if child_label is not None:
        out["label"] = str(child_label.text or "")
    child_timestamps = el.find("Timestamps")
    if child_timestamps is not None:
        import capo_cloudwatch.types.timestamps

        out["timestamps"] = capo_cloudwatch.types.timestamps._deserialize_query(
            child_timestamps
        )
    child_values = el.find("Values")
    if child_values is not None:
        import capo_cloudwatch.types.datapoint_values

        out["values"] = capo_cloudwatch.types.datapoint_values._deserialize_query(
            child_values
        )
    child_status_code = el.find("StatusCode")
    if child_status_code is not None:
        import capo_cloudwatch.types.status_code

        out["status_code"] = capo_cloudwatch.types.status_code._deserialize_query(
            child_status_code
        )
    child_messages = el.find("Messages")
    if child_messages is not None:
        import capo_cloudwatch.types.metric_data_result_messages

        out["messages"] = (
            capo_cloudwatch.types.metric_data_result_messages._deserialize_query(
                child_messages
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> MetricDataResult:
    out: MetricDataResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Timestamps") is not None:
        import capo_cloudwatch.types.timestamps

        out["timestamps"] = capo_cloudwatch.types.timestamps._deserialize_cbor(
            data["Timestamps"]
        )
    if data.get("Values") is not None:
        import capo_cloudwatch.types.datapoint_values

        out["values"] = capo_cloudwatch.types.datapoint_values._deserialize_cbor(
            data["Values"]
        )
    if data.get("StatusCode") is not None:
        import capo_cloudwatch.types.status_code

        out["status_code"] = capo_cloudwatch.types.status_code._deserialize_cbor(
            data["StatusCode"]
        )
    if data.get("Messages") is not None:
        import capo_cloudwatch.types.metric_data_result_messages

        out["messages"] = (
            capo_cloudwatch.types.metric_data_result_messages._deserialize_cbor(
                data["Messages"]
            )
        )
    return out
