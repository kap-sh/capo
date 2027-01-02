"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#AudioFeatures``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.meeting_feature_status


class AudioFeatures(TypedDict, closed=True):
    echo_reduction: NotRequired[
        "capo_chime_sdk_meetings.types.meeting_feature_status.MeetingFeatureStatus"
    ]
    """<p>Makes echo reduction available to clients who connect to the meeting.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AudioFeatures) -> dict:
    out: dict = {}
    if "echo_reduction" in value:
        import capo_chime_sdk_meetings.types.meeting_feature_status

        out["EchoReduction"] = (
            capo_chime_sdk_meetings.types.meeting_feature_status._serialize_json(
                value["echo_reduction"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AudioFeatures:
    out: AudioFeatures = {}  # type: ignore[typeddict-item]
    if data.get("EchoReduction") is not None:
        import capo_chime_sdk_meetings.types.meeting_feature_status

        out["echo_reduction"] = (
            capo_chime_sdk_meetings.types.meeting_feature_status._deserialize_json(
                data["EchoReduction"]
            )
        )
    return out
