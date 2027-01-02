"""Generated from Smithy shape ``com.amazonaws.guardduty#CreatePublishingDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class CreatePublishingDestinationResponse(TypedDict, closed=True):
    destination_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the publishing destination that is created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePublishingDestinationResponse:
    out: CreatePublishingDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinationId") is not None:
        out["destination_id"] = data["destinationId"]
    return out
