"""Generated from Smithy shape ``com.amazonaws.wickr#DeleteSecurityGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id


class DeleteSecurityGroupRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network from which the security group will be deleted.</p>"""
    group_id: "capo_wickr.types.generic_string.GenericString"
    """<p>The unique identifier of the security group to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSecurityGroupRequest) -> dict:
    out: dict = {}
    return out
