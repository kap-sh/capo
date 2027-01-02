"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DescribeAlarmsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.composite_alarms
    import capo_cloudwatch.types.log_alarms
    import capo_cloudwatch.types.metric_alarms
    import capo_cloudwatch.types.next_token


class DescribeAlarmsOutput(TypedDict, closed=True):
    composite_alarms: NotRequired[
        "capo_cloudwatch.types.composite_alarms.CompositeAlarms"
    ]
    """<p>The information about any composite alarms returned by the operation.</p>"""
    metric_alarms: NotRequired["capo_cloudwatch.types.metric_alarms.MetricAlarms"]
    """<p>The information about any metric alarms returned by the operation.</p>"""
    log_alarms: NotRequired["capo_cloudwatch.types.log_alarms.LogAlarms"]
    """<p>The information about any log alarms returned by the operation.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token that marks the start of the next batch of returned results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeAlarmsOutput:
    out: DescribeAlarmsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CompositeAlarms") is not None:
        import capo_cloudwatch.types.composite_alarms

        out["composite_alarms"] = (
            capo_cloudwatch.types.composite_alarms._deserialize_aws_json_1_0(
                data["CompositeAlarms"]
            )
        )
    if data.get("MetricAlarms") is not None:
        import capo_cloudwatch.types.metric_alarms

        out["metric_alarms"] = (
            capo_cloudwatch.types.metric_alarms._deserialize_aws_json_1_0(
                data["MetricAlarms"]
            )
        )
    if data.get("LogAlarms") is not None:
        import capo_cloudwatch.types.log_alarms

        out["log_alarms"] = capo_cloudwatch.types.log_alarms._deserialize_aws_json_1_0(
            data["LogAlarms"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAlarmsOutput:
    out: DescribeAlarmsOutput = {}  # type: ignore[typeddict-item]
    child_composite_alarms = el.find("CompositeAlarms")
    if child_composite_alarms is not None:
        import capo_cloudwatch.types.composite_alarms

        out["composite_alarms"] = (
            capo_cloudwatch.types.composite_alarms._deserialize_query(
                child_composite_alarms
            )
        )
    child_metric_alarms = el.find("MetricAlarms")
    if child_metric_alarms is not None:
        import capo_cloudwatch.types.metric_alarms

        out["metric_alarms"] = capo_cloudwatch.types.metric_alarms._deserialize_query(
            child_metric_alarms
        )
    child_log_alarms = el.find("LogAlarms")
    if child_log_alarms is not None:
        import capo_cloudwatch.types.log_alarms

        out["log_alarms"] = capo_cloudwatch.types.log_alarms._deserialize_query(
            child_log_alarms
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeAlarmsOutput:
    out: DescribeAlarmsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CompositeAlarms") is not None:
        import capo_cloudwatch.types.composite_alarms

        out["composite_alarms"] = (
            capo_cloudwatch.types.composite_alarms._deserialize_cbor(
                data["CompositeAlarms"]
            )
        )
    if data.get("MetricAlarms") is not None:
        import capo_cloudwatch.types.metric_alarms

        out["metric_alarms"] = capo_cloudwatch.types.metric_alarms._deserialize_cbor(
            data["MetricAlarms"]
        )
    if data.get("LogAlarms") is not None:
        import capo_cloudwatch.types.log_alarms

        out["log_alarms"] = capo_cloudwatch.types.log_alarms._deserialize_cbor(
            data["LogAlarms"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
