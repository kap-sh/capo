"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.timestamp


class ContactList(TypedDict, closed=True):
    contact_list_name: NotRequired["capo_sesv2.types.contact_list_name.ContactListName"]
    """<p>The name of the contact list.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>A timestamp noting the last time the contact list was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactList:
    out: ContactList = {}  # type: ignore[typeddict-item]
    if data.get("ContactListName") is not None:
        out["contact_list_name"] = data["ContactListName"]
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    return out
