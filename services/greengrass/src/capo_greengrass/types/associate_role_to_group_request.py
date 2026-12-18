"""Generated from Smithy shape ``com.amazonaws.greengrass#AssociateRoleToGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class AssociateRoleToGroupRequest(TypedDict, closed=True):
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""
    role_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the role you wish to associate with this group. The existence of the role is not validated."""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateRoleToGroupRequest) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    return out


def deserialize_json(data: dict) -> AssociateRoleToGroupRequest:
    out: AssociateRoleToGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    else:
        out["group_id"] = ""
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
