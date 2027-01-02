"""Generated from Smithy shape ``com.amazonaws.medialive#SrtListenerSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string
    import capo_medialive.types.srt_listener_decryption


class SrtListenerSettings(TypedDict, closed=True):
    decryption: NotRequired[
        "capo_medialive.types.srt_listener_decryption.SrtListenerDecryption"
    ]
    minimum_latency: NotRequired["capo_medialive.types.__integer.__integer"]
    """The preferred latency (in milliseconds) for implementing packet loss and recovery. Range 120-15000."""
    stream_id: NotRequired["capo_medialive.types.__string.__string"]
    """The stream ID, if the upstream system uses this identifier."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SrtListenerSettings:
    out: SrtListenerSettings = {}  # type: ignore[typeddict-item]
    if data.get("decryption") is not None:
        import capo_medialive.types.srt_listener_decryption

        out["decryption"] = (
            capo_medialive.types.srt_listener_decryption._deserialize_json(
                data["decryption"]
            )
        )
    if data.get("minimumLatency") is not None:
        out["minimum_latency"] = data["minimumLatency"]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    return out
