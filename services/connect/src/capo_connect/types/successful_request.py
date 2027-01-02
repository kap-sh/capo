"""Generated from Smithy shape ``com.amazonaws.connect#SuccessfulRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id
    import capo_connect.types.request_identifier


class SuccessfulRequest(TypedDict, closed=True):
    request_identifier: NotRequired[
        "capo_connect.types.request_identifier.RequestIdentifier"
    ]
    """<p>Request identifier provided in the API call in the ContactDataRequest to create a contact.</p>"""
    contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The contactId of the contact that was created successfully.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulRequest:
    out: SuccessfulRequest = {}  # type: ignore[typeddict-item]
    if data.get("RequestIdentifier") is not None:
        out["request_identifier"] = data["RequestIdentifier"]
    if data.get("ContactId") is not None:
        out["contact_id"] = data["ContactId"]
    return out
