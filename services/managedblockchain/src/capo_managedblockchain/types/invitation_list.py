"""Generated from Smithy shape ``com.amazonaws.managedblockchain#InvitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.invitation

InvitationList: TypeAlias = list["capo_managedblockchain.types.invitation.Invitation"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InvitationList:
    import capo_managedblockchain.types.invitation

    out: InvitationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.invitation.deserialize_json(item))
    return out
