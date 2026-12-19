"""Generated from Smithy shape ``com.amazonaws.sesv2#ListContactsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.list_of_contacts
    import capo_sesv2.types.next_token


class ListContactsResponse(TypedDict, closed=True):
    contacts: NotRequired["capo_sesv2.types.list_of_contacts.ListOfContacts"]
    """<p>The contacts present in a specific contact list.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A string token indicating that there might be additional contacts available to be listed. Copy this token to a subsequent call to <code>ListContacts</code> with the same parameters to retrieve the next page of contacts.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListContactsResponse) -> dict:
    out: dict = {}
    if "contacts" in value:
        import capo_sesv2.types.list_of_contacts

        out["Contacts"] = capo_sesv2.types.list_of_contacts.serialize_json(
            value["contacts"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListContactsResponse:
    out: ListContactsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Contacts") is not None:
        import capo_sesv2.types.list_of_contacts

        out["contacts"] = capo_sesv2.types.list_of_contacts.deserialize_json(
            data["Contacts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListContactsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contacts" in value:
        import capo_sesv2.types.list_of_contacts

        out["contacts"] = capo_sesv2.types.list_of_contacts.redact_sensitive(
            value["contacts"]
        )
    return out
