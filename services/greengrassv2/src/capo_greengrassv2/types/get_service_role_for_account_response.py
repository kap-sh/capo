"""Generated from Smithy shape ``com.amazonaws.greengrassv2#GetServiceRoleForAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class GetServiceRoleForAccountResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>The time when the service role was associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region.</p>"""
    role_arn: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>The ARN of the service role that is associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceRoleForAccountResponse:
    out: GetServiceRoleForAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
