"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2VolumeAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsEc2VolumeAttachment(TypedDict, closed=True):
    attach_time: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The datetime when the attachment initiated.</p>"""
    delete_on_termination: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether the EBS volume is deleted when the EC2 instance is terminated.</p>"""
    instance_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the EC2 instance.</p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The attachment state of the volume. Valid values are as follows:</p> <ul> <li> <p> <code>attaching</code> </p> </li> <li> <p> <code>attached</code> </p> </li> <li> <p> <code>busy</code> </p> </li> <li> <p> <code>detaching</code> </p> </li> <li> <p> <code>detached</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2VolumeAttachment) -> dict:
    out: dict = {}
    if "attach_time" in value:
        out["AttachTime"] = value["attach_time"]
    if "delete_on_termination" in value:
        out["DeleteOnTermination"] = value["delete_on_termination"]
    if "instance_id" in value:
        out["InstanceId"] = value["instance_id"]
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsEc2VolumeAttachment:
    out: AwsEc2VolumeAttachment = {}  # type: ignore[typeddict-item]
    if data.get("AttachTime") is not None:
        out["attach_time"] = data["AttachTime"]
    if data.get("DeleteOnTermination") is not None:
        out["delete_on_termination"] = data["DeleteOnTermination"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
