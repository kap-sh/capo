"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SipMediaApplicationCall``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.guid_string


class SipMediaApplicationCall(TypedDict, closed=True):
    transaction_id: NotRequired["capo_chime_sdk_voice.types.guid_string.GuidString"]
    """<p>The call's transaction ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SipMediaApplicationCall:
    out: SipMediaApplicationCall = {}  # type: ignore[typeddict-item]
    if data.get("TransactionId") is not None:
        out["transaction_id"] = data["TransactionId"]
    return out
