"""Generated from Smithy shape ``com.amazonaws.socialmessaging#GetLinkedWhatsAppBusinessAccountPhoneNumberOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.whats_app_call_settings
    import capo_socialmessaging.types.whats_app_phone_number_detail


class GetLinkedWhatsAppBusinessAccountPhoneNumberOutput(TypedDict, closed=True):
    phone_number: NotRequired[
        "capo_socialmessaging.types.whats_app_phone_number_detail.WhatsAppPhoneNumberDetail"
    ]
    linked_whats_app_business_account_id: NotRequired[
        "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    ]
    """<p>The WABA identifier linked to the phone number, formatted as <code>waba-01234567890123456789012345678901</code>.</p>"""
    call_settings: NotRequired[
        "capo_socialmessaging.types.whats_app_call_settings.WhatsAppCallSettings"
    ]
    """<p>The calling settings configured for the phone number. This value is absent when calling is not configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLinkedWhatsAppBusinessAccountPhoneNumberOutput:
    out: GetLinkedWhatsAppBusinessAccountPhoneNumberOutput = {}  # type: ignore[typeddict-item]
    if data.get("phoneNumber") is not None:
        import capo_socialmessaging.types.whats_app_phone_number_detail

        out["phone_number"] = (
            capo_socialmessaging.types.whats_app_phone_number_detail._deserialize_json(
                data["phoneNumber"]
            )
        )
    if data.get("linkedWhatsAppBusinessAccountId") is not None:
        out["linked_whats_app_business_account_id"] = data[
            "linkedWhatsAppBusinessAccountId"
        ]
    if data.get("callSettings") is not None:
        import capo_socialmessaging.types.whats_app_call_settings

        out["call_settings"] = (
            capo_socialmessaging.types.whats_app_call_settings._deserialize_json(
                data["callSettings"]
            )
        )
    return out
