"""Generated from Smithy shape ``com.amazonaws.managedblockchain#RejectInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class RejectInvitationInput(TypedDict, closed=True):
    invitation_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the invitation to reject.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RejectInvitationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> RejectInvitationInput:
    out: RejectInvitationInput = {}  # type: ignore[typeddict-item]
    if data.get("InvitationId") is not None:
        out["invitation_id"] = data["InvitationId"]
    else:
        out["invitation_id"] = ""
    return out
