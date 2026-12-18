"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppUsernameSuggestionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.whats_app_phone_number_id


class ListWhatsAppUsernameSuggestionsInput(TypedDict, closed=True):
    origination_phone_number_id: (
        "capo_socialmessaging.types.whats_app_phone_number_id.WhatsAppPhoneNumberId"
    )
    """<p>The unique identifier of the phone number to list username suggestions for. The phone number identifiers are formatted as <code>phone-number-id-01234567890123456789012345678901</code>. Use <code>GetLinkedWhatsAppBusinessAccount</code> to find a phone number's ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListWhatsAppUsernameSuggestionsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListWhatsAppUsernameSuggestionsInput:
    out: ListWhatsAppUsernameSuggestionsInput = {}  # type: ignore[typeddict-item]
    if data.get("originationPhoneNumberId") is not None:
        out["origination_phone_number_id"] = data["originationPhoneNumberId"]
    else:
        out["origination_phone_number_id"] = ""
    return out
