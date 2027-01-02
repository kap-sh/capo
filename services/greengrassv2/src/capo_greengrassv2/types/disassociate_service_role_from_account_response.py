"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DisassociateServiceRoleFromAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class DisassociateServiceRoleFromAccountResponse(TypedDict, closed=True):
    disassociated_at: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>The time when the service role was disassociated from IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateServiceRoleFromAccountResponse:
    out: DisassociateServiceRoleFromAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("DisassociatedAt") is not None:
        out["disassociated_at"] = data["DisassociatedAt"]
    return out
