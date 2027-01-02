"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteProfileObjectTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.message


class DeleteProfileObjectTypeResponse(TypedDict, closed=True):
    message: "capo_customer_profiles.types.message.message"
    """<p>A message that indicates the delete request is done.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteProfileObjectTypeResponse:
    out: DeleteProfileObjectTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
