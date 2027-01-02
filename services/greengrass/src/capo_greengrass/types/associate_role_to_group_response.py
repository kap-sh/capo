"""Generated from Smithy shape ``com.amazonaws.greengrass#AssociateRoleToGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class AssociateRoleToGroupResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the role ARN was associated with the group."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateRoleToGroupResponse:
    out: AssociateRoleToGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    return out
