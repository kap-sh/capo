"""Generated from Smithy shape ``com.amazonaws.greengrass#DisassociateServiceRoleFromAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class DisassociateServiceRoleFromAccountResponse(TypedDict, closed=True):
    disassociated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time when the service role was disassociated from the account."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateServiceRoleFromAccountResponse:
    out: DisassociateServiceRoleFromAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("DisassociatedAt") is not None:
        out["disassociated_at"] = data["DisassociatedAt"]
    return out
