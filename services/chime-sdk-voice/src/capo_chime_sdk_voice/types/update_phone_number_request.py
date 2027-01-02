"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdatePhoneNumberRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.calling_name
    import capo_chime_sdk_voice.types.phone_number_name
    import capo_chime_sdk_voice.types.phone_number_product_type
    import capo_chime_sdk_voice.types.sensitive_non_empty_string


class UpdatePhoneNumberRequest(TypedDict, closed=True):
    phone_number_id: (
        "capo_chime_sdk_voice.types.sensitive_non_empty_string.SensitiveNonEmptyString"
    )
    """<p>The phone number ID.</p>"""
    product_type: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_product_type.PhoneNumberProductType"
    ]
    """<p>The product type.</p>"""
    calling_name: NotRequired["capo_chime_sdk_voice.types.calling_name.CallingName"]
    """<p>The outbound calling name associated with the phone number.</p>"""
    name: NotRequired["capo_chime_sdk_voice.types.phone_number_name.PhoneNumberName"]
    """<p>Specifies the updated name assigned to one or more phone numbers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePhoneNumberRequest) -> dict:
    out: dict = {}
    if "product_type" in value:
        import capo_chime_sdk_voice.types.phone_number_product_type

        out["ProductType"] = (
            capo_chime_sdk_voice.types.phone_number_product_type._serialize_json(
                value["product_type"]
            )
        )
    if "calling_name" in value:
        out["CallingName"] = value["calling_name"]
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _redact_sensitive(value: UpdatePhoneNumberRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number_id" in value:
        out["phone_number_id"] = "*** Sensitive Data Redacted ***"
    if "calling_name" in value:
        out["calling_name"] = "*** Sensitive Data Redacted ***"
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
