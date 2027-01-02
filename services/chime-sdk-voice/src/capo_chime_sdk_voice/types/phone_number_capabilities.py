"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberCapabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.nullable_boolean


class PhoneNumberCapabilities(TypedDict, closed=True):
    inbound_call: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies inbound calling for the specified phone number.</p>"""
    outbound_call: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies outbound calling for the specified phone number.</p>"""
    inbound_sms: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies inbound SMS messaging for the specified phone number.</p>"""
    outbound_sms: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies outbound SMS messaging for the specified phone number.</p>"""
    inbound_mms: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies inbound MMS messaging for the specified phone number.</p>"""
    outbound_mms: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Allows or denies inbound MMS messaging for the specified phone number.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberCapabilities:
    out: PhoneNumberCapabilities = {}  # type: ignore[typeddict-item]
    if data.get("InboundCall") is not None:
        out["inbound_call"] = data["InboundCall"]
    if data.get("OutboundCall") is not None:
        out["outbound_call"] = data["OutboundCall"]
    if data.get("InboundSMS") is not None:
        out["inbound_sms"] = data["InboundSMS"]
    if data.get("OutboundSMS") is not None:
        out["outbound_sms"] = data["OutboundSMS"]
    if data.get("InboundMMS") is not None:
        out["inbound_mms"] = data["InboundMMS"]
    if data.get("OutboundMMS") is not None:
        out["outbound_mms"] = data["OutboundMMS"]
    return out
