"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#VideoFeatures``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.video_resolution


class VideoFeatures(TypedDict, closed=True):
    max_resolution: NotRequired[
        "capo_chime_sdk_meetings.types.video_resolution.VideoResolution"
    ]
    """<p>The maximum video resolution for the meeting. Applies to all attendees.</p> <note> <p>Defaults to <code>HD</code>. To use <code>FHD</code>, you must also provide a <code>MeetingFeatures:Attendee:MaxCount</code> value and override the default size limit of 250 attendees.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VideoFeatures) -> dict:
    out: dict = {}
    if "max_resolution" in value:
        import capo_chime_sdk_meetings.types.video_resolution

        out["MaxResolution"] = (
            capo_chime_sdk_meetings.types.video_resolution._serialize_json(
                value["max_resolution"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VideoFeatures:
    out: VideoFeatures = {}  # type: ignore[typeddict-item]
    if data.get("MaxResolution") is not None:
        import capo_chime_sdk_meetings.types.video_resolution

        out["max_resolution"] = (
            capo_chime_sdk_meetings.types.video_resolution._deserialize_json(
                data["MaxResolution"]
            )
        )
    return out
