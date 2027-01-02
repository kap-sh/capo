"""Generated from Smithy shape ``com.amazonaws.greengrass#GetAssociatedRoleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetAssociatedRoleResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time when the role was associated with the group."""
    role_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the role that is associated with the group."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssociatedRoleResponse:
    out: GetAssociatedRoleResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
