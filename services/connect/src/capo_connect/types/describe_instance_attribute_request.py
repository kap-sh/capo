"""Generated from Smithy shape ``com.amazonaws.connect#DescribeInstanceAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_attribute_type
    import capo_connect.types.instance_id


class DescribeInstanceAttributeRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    attribute_type: "capo_connect.types.instance_attribute_type.InstanceAttributeType"
    """<p>The type of attribute.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeInstanceAttributeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeInstanceAttributeRequest:
    out: DescribeInstanceAttributeRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("AttributeType") is not None:
        import capo_connect.types.instance_attribute_type

        out["attribute_type"] = (
            capo_connect.types.instance_attribute_type.deserialize_json(
                data["AttributeType"]
            )
        )
    else:
        import typing

        out["attribute_type"] = typing.cast(
            "capo_connect.types.instance_attribute_type.InstanceAttributeType", ""
        )
    return out
