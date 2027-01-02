"""Generated from Smithy shape ``com.amazonaws.wickr#DeleteSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id


class DeleteSecurityGroupResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the result of the security group deletion operation.</p>"""
    network_id: NotRequired["capo_wickr.types.network_id.NetworkId"]
    """<p>The ID of the network from which the security group was deleted.</p>"""
    group_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The ID of the security group that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteSecurityGroupResponse:
    out: DeleteSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    return out
