"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#AssociatePhoneNumbersWithVoiceConnectorGroupRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.e164_phone_number_list
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.nullable_boolean


class AssociatePhoneNumbersWithVoiceConnectorGroupRequest(TypedDict, closed=True):
    voice_connector_group_id: (
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    )
    """<p>The Amazon Chime SDK Voice Connector group ID.</p>"""
    e164_phone_numbers: (
        "capo_chime_sdk_voice.types.e164_phone_number_list.E164PhoneNumberList"
    )
    """<p>List of phone numbers, in E.164 format.</p>"""
    force_associate: NotRequired[
        "capo_chime_sdk_voice.types.nullable_boolean.NullableBoolean"
    ]
    """<p>If true, associates the provided phone numbers with the provided Amazon Chime SDK Voice Connector Group and removes any previously existing associations. If false, does not associate any phone numbers that have previously existing associations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatePhoneNumbersWithVoiceConnectorGroupRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.e164_phone_number_list

    out["E164PhoneNumbers"] = (
        capo_chime_sdk_voice.types.e164_phone_number_list._serialize_json(
            value["e164_phone_numbers"]
        )
    )
    if "force_associate" in value:
        out["ForceAssociate"] = value["force_associate"]
    return out


def _redact_sensitive(
    value: AssociatePhoneNumbersWithVoiceConnectorGroupRequest,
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
