"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RcsCardContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.rcs_card_description
    import capo_pinpoint_sms_voice_v2.types.rcs_card_media
    import capo_pinpoint_sms_voice_v2.types.rcs_card_suggested_action_list
    import capo_pinpoint_sms_voice_v2.types.rcs_card_title


class RcsCardContent(TypedDict, closed=True):
    title: NotRequired["capo_pinpoint_sms_voice_v2.types.rcs_card_title.RcsCardTitle"]
    """<p>The title of the card. Maximum 200 characters.</p>"""
    description: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.rcs_card_description.RcsCardDescription"
    ]
    """<p>The description text of the card. Maximum 2000 characters.</p>"""
    media: NotRequired["capo_pinpoint_sms_voice_v2.types.rcs_card_media.RcsCardMedia"]
    """<p>The media content of the card, including the file URL, optional thumbnail, and display height.</p>"""
    suggestions: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.rcs_card_suggested_action_list.RcsCardSuggestedActionList"
    ]
    """<p>Card-level suggested actions. Maximum 4 suggestions per card.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RcsCardContent) -> dict:
    out: dict = {}
    if "title" in value:
        out["Title"] = value["title"]
    if "description" in value:
        out["Description"] = value["description"]
    if "media" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_card_media

        out["Media"] = (
            capo_pinpoint_sms_voice_v2.types.rcs_card_media._serialize_aws_json_1_0(
                value["media"]
            )
        )
    if "suggestions" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_card_suggested_action_list

        out["Suggestions"] = (
            capo_pinpoint_sms_voice_v2.types.rcs_card_suggested_action_list._serialize_aws_json_1_0(
                value["suggestions"]
            )
        )
    return out
