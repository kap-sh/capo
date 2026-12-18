"""Generated from Smithy shape ``com.amazonaws.connect#DescribeMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.metric_id


class DescribeMetricRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    metric_id: "capo_connect.types.metric_id.MetricId"
    """<p>The identifier of the metric to describe. Adding the <code>$SAVED</code> qualifier will describe the saved version of the metric. Adding <code>$LATEST</code> or omitting a qualifier will describe the published version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeMetricRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeMetricRequest:
    out: DescribeMetricRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("MetricId") is not None:
        out["metric_id"] = data["MetricId"]
    else:
        out["metric_id"] = ""
    return out
