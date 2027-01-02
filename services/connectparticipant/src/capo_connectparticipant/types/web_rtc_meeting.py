"""Generated from Smithy shape ``com.amazonaws.connectparticipant#WebRTCMeeting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.guid_string
    import capo_connectparticipant.types.meeting_features_configuration
    import capo_connectparticipant.types.web_rtc_media_placement


class WebRTCMeeting(TypedDict, closed=True):
    media_placement: NotRequired[
        "capo_connectparticipant.types.web_rtc_media_placement.WebRTCMediaPlacement"
    ]
    """<p>The media placement for the meeting.</p>"""
    meeting_features: NotRequired[
        "capo_connectparticipant.types.meeting_features_configuration.MeetingFeaturesConfiguration"
    ]
    meeting_id: NotRequired["capo_connectparticipant.types.guid_string.GuidString"]
    """<p>The Amazon Chime SDK meeting ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WebRTCMeeting:
    out: WebRTCMeeting = {}  # type: ignore[typeddict-item]
    if data.get("MediaPlacement") is not None:
        import capo_connectparticipant.types.web_rtc_media_placement

        out["media_placement"] = (
            capo_connectparticipant.types.web_rtc_media_placement._deserialize_json(
                data["MediaPlacement"]
            )
        )
    if data.get("MeetingFeatures") is not None:
        import capo_connectparticipant.types.meeting_features_configuration

        out["meeting_features"] = (
            capo_connectparticipant.types.meeting_features_configuration._deserialize_json(
                data["MeetingFeatures"]
            )
        )
    if data.get("MeetingId") is not None:
        out["meeting_id"] = data["MeetingId"]
    return out
