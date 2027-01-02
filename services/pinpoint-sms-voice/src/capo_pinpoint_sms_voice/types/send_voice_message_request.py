"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#SendVoiceMessageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.non_empty_string
    import capo_pinpoint_sms_voice.types.string
    import capo_pinpoint_sms_voice.types.voice_message_content
    import capo_pinpoint_sms_voice.types.word_characters_with_delimiters


class SendVoiceMessageRequest(TypedDict, closed=True):
    caller_id: NotRequired["capo_pinpoint_sms_voice.types.string.String"]
    """The phone number that appears on recipients' devices when they receive the message."""
    configuration_set_name: NotRequired[
        "capo_pinpoint_sms_voice.types.word_characters_with_delimiters.WordCharactersWithDelimiters"
    ]
    """The name of the configuration set that you want to use to send the message."""
    content: NotRequired[
        "capo_pinpoint_sms_voice.types.voice_message_content.VoiceMessageContent"
    ]
    destination_phone_number: NotRequired[
        "capo_pinpoint_sms_voice.types.non_empty_string.NonEmptyString"
    ]
    """The phone number that you want to send the voice message to."""
    origination_phone_number: NotRequired[
        "capo_pinpoint_sms_voice.types.non_empty_string.NonEmptyString"
    ]
    """The phone number that Amazon Pinpoint should use to send the voice message. This isn't necessarily the phone number that appears on recipients' devices when they receive the message, because you can specify a CallerId parameter in the request."""


# --- restJson1 ser/de ---
def _serialize_json(value: SendVoiceMessageRequest) -> dict:
    out: dict = {}
    if "caller_id" in value:
        out["CallerId"] = value["caller_id"]
    if "configuration_set_name" in value:
        out["ConfigurationSetName"] = value["configuration_set_name"]
    if "content" in value:
        import capo_pinpoint_sms_voice.types.voice_message_content

        out["Content"] = (
            capo_pinpoint_sms_voice.types.voice_message_content._serialize_json(
                value["content"]
            )
        )
    if "destination_phone_number" in value:
        out["DestinationPhoneNumber"] = value["destination_phone_number"]
    if "origination_phone_number" in value:
        out["OriginationPhoneNumber"] = value["origination_phone_number"]
    return out
