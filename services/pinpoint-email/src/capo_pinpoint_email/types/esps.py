"""Generated from Smithy shape ``com.amazonaws.pinpointemail#Esps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.esp

Esps: TypeAlias = list["capo_pinpoint_email.types.esp.Esp"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Esps:
    return [item for item in data if item is not None]
