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
def serialize_json(value: DeleteMemberInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMemberInput:
    out: DeleteMemberInput = {}  # type: ignore[typeddict-item]
    if data.get("NetworkId") is not None:
        out["network_id"] = data["NetworkId"]
    else:
        out["network_id"] = ""
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    else:
        out["member_id"] = ""
    return out
