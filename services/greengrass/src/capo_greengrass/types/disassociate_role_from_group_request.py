"""Generated from Smithy shape ``com.amazonaws.greengrass#DisassociateRoleFromGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class DisassociateRoleFromGroupRequest(TypedDict, closed=True):
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateRoleFromGroupRequest) -> dict:
    out: dict = {}
    return out
