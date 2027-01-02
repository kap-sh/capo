"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DisassociateStreamForSegmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to1000


class DisassociateStreamForSegmentsResponse(TypedDict, closed=True):
    message: NotRequired["capo_customer_profiles.types.string1_to1000.string1To1000"]
    """<p>A confirmation message indicating the stream was disassociated successfully. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateStreamForSegmentsResponse:
    out: DisassociateStreamForSegmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
