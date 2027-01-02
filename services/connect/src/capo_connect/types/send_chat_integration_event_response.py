"""Generated from Smithy shape ``com.amazonaws.connect#SendChatIntegrationEventResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id
    import capo_connect.types.new_chat_created


class SendChatIntegrationEventResponse(TypedDict, closed=True):
    initial_contact_id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>Identifier of chat contact used to handle integration event. This may be null if the integration event is not valid without an already existing chat contact.</p>"""
    new_chat_created: NotRequired["capo_connect.types.new_chat_created.NewChatCreated"]
    """<p>Whether handling the integration event resulted in creating a new chat or acting on existing chat.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendChatIntegrationEventResponse:
    out: SendChatIntegrationEventResponse = {}  # type: ignore[typeddict-item]
    if data.get("InitialContactId") is not None:
        out["initial_contact_id"] = data["InitialContactId"]
    if data.get("NewChatCreated") is not None:
        out["new_chat_created"] = data["NewChatCreated"]
    return out
