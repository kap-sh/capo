"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAnalyticsWidgetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_id
    import capo_connect.types.instance_id


class DescribeAnalyticsWidgetRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    widget_id: "capo_connect.types.analytics_widget_id.AnalyticsWidgetId"
    """<p>The identifier of the widget.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAnalyticsWidgetRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAnalyticsWidgetRequest:
    out: DescribeAnalyticsWidgetRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("WidgetId") is not None:
        out["widget_id"] = data["WidgetId"]
    else:
        out["widget_id"] = ""
    return out
