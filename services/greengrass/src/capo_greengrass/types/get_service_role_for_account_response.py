"""Generated from Smithy shape ``com.amazonaws.greengrass#GetServiceRoleForAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetServiceRoleForAccountResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time when the service role was associated with the account."""
    role_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the role which is associated with the account."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceRoleForAccountResponse:
    out: GetServiceRoleForAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
