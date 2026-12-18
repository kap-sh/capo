"""Generated from Smithy shape ``com.amazonaws.connect#DescribeQuickConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.quick_connect_id


class DescribeQuickConnectRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    quick_connect_id: "capo_connect.types.quick_connect_id.QuickConnectId"
    """<p>The identifier for the quick connect.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeQuickConnectRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeQuickConnectRequest:
    out: DescribeQuickConnectRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("QuickConnectId") is not None:
        out["quick_connect_id"] = data["QuickConnectId"]
    else:
        out["quick_connect_id"] = ""
    return out
