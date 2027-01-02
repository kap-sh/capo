"""Generated from Smithy shape ``com.amazonaws.connect#CreatePersistentContactAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id


class CreatePersistentContactAssociationResponse(TypedDict, closed=True):
    continued_from_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The contactId from which a persistent chat session is started. This field is populated only for persistent chat.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePersistentContactAssociationResponse:
    out: CreatePersistentContactAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContinuedFromContactId") is not None:
        out["continued_from_contact_id"] = data["ContinuedFromContactId"]
    return out
