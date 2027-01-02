"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#VoiceMessageContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.call_instructions_message_type
    import capo_pinpoint_sms_voice.types.plain_text_message_type
    import capo_pinpoint_sms_voice.types.ssml_message_type


class VoiceMessageContent(TypedDict, closed=True):
    call_instructions_message: NotRequired[
        "capo_pinpoint_sms_voice.types.call_instructions_message_type.CallInstructionsMessageType"
    ]
    plain_text_message: NotRequired[
        "capo_pinpoint_sms_voice.types.plain_text_message_type.PlainTextMessageType"
    ]
    ssml_message: NotRequired[
        "capo_pinpoint_sms_voice.types.ssml_message_type.SSMLMessageType"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceMessageContent) -> dict:
    out: dict = {}
    if "call_instructions_message" in value:
        import capo_pinpoint_sms_voice.types.call_instructions_message_type

        out["CallInstructionsMessage"] = (
            capo_pinpoint_sms_voice.types.call_instructions_message_type._serialize_json(
                value["call_instructions_message"]
            )
        )
    if "plain_text_message" in value:
        import capo_pinpoint_sms_voice.types.plain_text_message_type

        out["PlainTextMessage"] = (
            capo_pinpoint_sms_voice.types.plain_text_message_type._serialize_json(
                value["plain_text_message"]
            )
        )
    if "ssml_message" in value:
        import capo_pinpoint_sms_voice.types.ssml_message_type

        out["SSMLMessage"] = (
            capo_pinpoint_sms_voice.types.ssml_message_type._serialize_json(
                value["ssml_message"]
            )
        )
    return out
