"""Generated from Smithy shape ``com.amazonaws.guardduty#Invitations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.invitation

Invitations: TypeAlias = list["capo_guardduty.types.invitation.Invitation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Invitations:
    import capo_guardduty.types.invitation

    out: Invitations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.invitation._deserialize_json(item))
    return out
