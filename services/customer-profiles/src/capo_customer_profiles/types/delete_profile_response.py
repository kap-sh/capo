"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.message


class DeleteProfileResponse(TypedDict, closed=True):
    message: NotRequired["capo_customer_profiles.types.message.message"]
    """<p>A message that indicates the delete request is done.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteProfileResponse:
    out: DeleteProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
