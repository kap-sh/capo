"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DisassociatePhoneNumbersFromVoiceConnectorRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.e164_phone_number_list
    import capo_chime_sdk_voice.types.voice_connector_id


class DisassociatePhoneNumbersFromVoiceConnectorRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    e164_phone_numbers: (
        "capo_chime_sdk_voice.types.e164_phone_number_list.E164PhoneNumberList"
    )
    """<p>List of phone numbers, in E.164 format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociatePhoneNumbersFromVoiceConnectorRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.e164_phone_number_list

    out["E164PhoneNumbers"] = (
        capo_chime_sdk_voice.types.e164_phone_number_list._serialize_json(
            value["e164_phone_numbers"]
        )
    )
    return out


def _redact_sensitive(
    value: DisassociatePhoneNumbersFromVoiceConnectorRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "e164_phone_numbers" in value:
        import capo_chime_sdk_voice.types.e164_phone_number_list

        out["e164_phone_numbers"] = (
            capo_chime_sdk_voice.types.e164_phone_number_list._redact_sensitive(
                value["e164_phone_numbers"]
            )
        )
    return out
