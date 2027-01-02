"""Generated from Smithy shape ``com.amazonaws.chime#CreateMeetingDialOutResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.guid_string


class CreateMeetingDialOutResponse(TypedDict, closed=True):
    transaction_id: NotRequired["capo_chime.types.guid_string.GuidString"]
    """<p>Unique ID that tracks API calls.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMeetingDialOutResponse:
    out: CreateMeetingDialOutResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransactionId") is not None:
        out["transaction_id"] = data["TransactionId"]
    return out
