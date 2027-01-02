"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RcsContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_pinpoint_sms_voice_v2.errors import SerializationError
from capo_pinpoint_sms_voice_v2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.rcs_carousel
    import capo_pinpoint_sms_voice_v2.types.rcs_file_message
    import capo_pinpoint_sms_voice_v2.types.rcs_standalone_card
    import capo_pinpoint_sms_voice_v2.types.rcs_text_message


class RcsContentTextMessageMember(TypedDict, closed=True):
    TextMessage: "capo_pinpoint_sms_voice_v2.types.rcs_text_message.RcsTextMessage"


class RcsContentFileMessageMember(TypedDict, closed=True):
    FileMessage: "capo_pinpoint_sms_voice_v2.types.rcs_file_message.RcsFileMessage"


class RcsContentRichCardMember(TypedDict, closed=True):
    RichCard: "capo_pinpoint_sms_voice_v2.types.rcs_standalone_card.RcsStandaloneCard"


class RcsContentCarouselMember(TypedDict, closed=True):
    Carousel: "capo_pinpoint_sms_voice_v2.types.rcs_carousel.RcsCarousel"


RcsContent: TypeAlias = (
    RcsContentTextMessageMember
    | RcsContentFileMessageMember
    | RcsContentRichCardMember
    | RcsContentCarouselMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RcsContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RcsContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "TextMessage" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_text_message

        return {
            "TextMessage": capo_pinpoint_sms_voice_v2.types.rcs_text_message._serialize_aws_json_1_0(
                value["TextMessage"]
            )
        }
    elif "FileMessage" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_file_message

        return {
            "FileMessage": capo_pinpoint_sms_voice_v2.types.rcs_file_message._serialize_aws_json_1_0(
                value["FileMessage"]
            )
        }
    elif "RichCard" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_standalone_card

        return {
            "RichCard": capo_pinpoint_sms_voice_v2.types.rcs_standalone_card._serialize_aws_json_1_0(
                value["RichCard"]
            )
        }
    elif "Carousel" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_carousel

        return {
            "Carousel": capo_pinpoint_sms_voice_v2.types.rcs_carousel._serialize_aws_json_1_0(
                value["Carousel"]
            )
        }
    else:
        raise SerializationError("RcsContent: no variant present")
