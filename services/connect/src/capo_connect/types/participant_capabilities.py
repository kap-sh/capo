"""Generated from Smithy shape ``com.amazonaws.connect#ParticipantCapabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.screen_share_capability
    import capo_connect.types.video_capability


class ParticipantCapabilities(TypedDict, closed=True):
    video: NotRequired["capo_connect.types.video_capability.VideoCapability"]
    """<p>The configuration having the video and screen sharing capabilities for participants over the call.</p>"""
    screen_share: NotRequired[
        "capo_connect.types.screen_share_capability.ScreenShareCapability"
    ]
    """<p>The screen sharing capability that is enabled for the participant. <code>SEND</code> indicates the participant can share their screen.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantCapabilities) -> dict:
    out: dict = {}
    if "video" in value:
        import capo_connect.types.video_capability

        out["Video"] = capo_connect.types.video_capability._serialize_json(
            value["video"]
        )
    if "screen_share" in value:
        import capo_connect.types.screen_share_capability

        out["ScreenShare"] = capo_connect.types.screen_share_capability._serialize_json(
            value["screen_share"]
        )
    return out


def _deserialize_json(data: dict) -> ParticipantCapabilities:
    out: ParticipantCapabilities = {}  # type: ignore[typeddict-item]
    if data.get("Video") is not None:
        import capo_connect.types.video_capability

        out["video"] = capo_connect.types.video_capability._deserialize_json(
            data["Video"]
        )
    if data.get("ScreenShare") is not None:
        import capo_connect.types.screen_share_capability

        out["screen_share"] = (
            capo_connect.types.screen_share_capability._deserialize_json(
                data["ScreenShare"]
            )
        )
    return out
