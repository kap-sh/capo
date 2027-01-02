"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareInvitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.resource_share_invitation

ResourceShareInvitationList: TypeAlias = list[
    "capo_ram.types.resource_share_invitation.ResourceShareInvitation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceShareInvitationList:
    import capo_ram.types.resource_share_invitation

    out: ResourceShareInvitationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.resource_share_invitation._deserialize_json(item))
    return out
