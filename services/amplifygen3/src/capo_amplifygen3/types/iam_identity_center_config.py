"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IamIdentityCenterConfig``."""

from typing_extensions import NotRequired, TypedDict


class IamIdentityCenterConfig(TypedDict, closed=True):
    instance_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity Center instance.</p>"""
    group_id: NotRequired["str"]
    """<p>The ID of the IAM Identity Center group that is granted access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IamIdentityCenterConfig) -> dict:
    out: dict = {}
    if "instance_arn" in value:
        out["InstanceArn"] = value["instance_arn"]
    if "group_id" in value:
        out["GroupId"] = value["group_id"]
    return out


def _deserialize_json(data: dict) -> IamIdentityCenterConfig:
    out: IamIdentityCenterConfig = {}  # type: ignore[typeddict-item]
    if data.get("InstanceArn") is not None:
        out["instance_arn"] = data["InstanceArn"]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    return out
