"""Generated from Smithy shape ``com.amazonaws.connect#DisconnectReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.disconnect_reason_code


class DisconnectReason(TypedDict, closed=True):
    code: NotRequired["capo_connect.types.disconnect_reason_code.DisconnectReasonCode"]
    """<p>A code that indicates how the contact was terminated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisconnectReason) -> dict:
    out: dict = {}
    if "code" in value:
        out["Code"] = value["code"]
    return out
