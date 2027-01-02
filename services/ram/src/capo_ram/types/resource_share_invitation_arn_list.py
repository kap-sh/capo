"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareInvitationArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.string

ResourceShareInvitationArnList: TypeAlias = list["capo_ram.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceShareInvitationArnList) -> list:
    return list(value)
