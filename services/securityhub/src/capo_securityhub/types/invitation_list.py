"""Generated from Smithy shape ``com.amazonaws.securityhub#InvitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.invitation

InvitationList: TypeAlias = list["capo_securityhub.types.invitation.Invitation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvitationList:
    import capo_securityhub.types.invitation

    out: InvitationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.invitation._deserialize_json(item))
    return out
