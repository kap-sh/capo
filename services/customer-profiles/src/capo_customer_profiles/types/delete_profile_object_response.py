"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteProfileObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.message


class DeleteProfileObjectResponse(TypedDict, closed=True):
    message: NotRequired["capo_customer_profiles.types.message.message"]
    """<p>A message that indicates the delete request is done.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteProfileObjectResponse:
    out: DeleteProfileObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
