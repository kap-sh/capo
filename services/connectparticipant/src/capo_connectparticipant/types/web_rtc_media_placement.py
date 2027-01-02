"""Generated from Smithy shape ``com.amazonaws.connectparticipant#WebRTCMediaPlacement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.uri


class WebRTCMediaPlacement(TypedDict, closed=True):
    audio_host_url: NotRequired["capo_connectparticipant.types.uri.URI"]
    """<p>The audio host URL.</p>"""
    audio_fallback_url: NotRequired["capo_connectparticipant.types.uri.URI"]
    """<p>The audio fallback URL.</p>"""
    signaling_url: NotRequired["capo_connectparticipant.types.uri.URI"]
    """<p>The signaling URL.</p>"""
    event_ingestion_url: NotRequired["capo_connectparticipant.types.uri.URI"]
    """<p>The event ingestion URL to which you send client meeting events.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WebRTCMediaPlacement:
    out: WebRTCMediaPlacement = {}  # type: ignore[typeddict-item]
    if data.get("AudioHostUrl") is not None:
        out["audio_host_url"] = data["AudioHostUrl"]
    if data.get("AudioFallbackUrl") is not None:
        out["audio_fallback_url"] = data["AudioFallbackUrl"]
    if data.get("SignalingUrl") is not None:
        out["signaling_url"] = data["SignalingUrl"]
    if data.get("EventIngestionUrl") is not None:
        out["event_ingestion_url"] = data["EventIngestionUrl"]
    return out
