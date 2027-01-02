"""Generated from Smithy shape ``com.amazonaws.managedblockchain#DeleteMemberInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class DeleteMemberInput(TypedDict, closed=True):
    network_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the network from which the member is removed.</p>"""
    member_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the member to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteMemberInput) -> dict:
    out: dict = {}
    return out
