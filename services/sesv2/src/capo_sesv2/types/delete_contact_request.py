"""Generated from Smithy shape ``com.amazonaws.sesv2#DeleteContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_list_name
    import capo_sesv2.types.email_address


class DeleteContactRequest(TypedDict, closed=True):
    contact_list_name: "capo_sesv2.types.contact_list_name.ContactListName"
    """<p>The name of the contact list from which the contact should be removed.</p>"""
    email_address: "capo_sesv2.types.email_address.EmailAddress"
    """<p>The contact's email address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteContactRequest) -> dict:
    out: dict = {}
    return out
