"""Generated from Smithy shape ``com.amazonaws.medialive#SrtCallerSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string
    import capo_medialive.types.srt_caller_decryption


class SrtCallerSource(TypedDict, closed=True):
    decryption: NotRequired[
        "capo_medialive.types.srt_caller_decryption.SrtCallerDecryption"
    ]
    minimum_latency: NotRequired["capo_medialive.types.__integer.__integer"]
    """The preferred latency (in milliseconds) for implementing packet loss and recovery. Packet recovery is a key feature of SRT."""
    srt_listener_address: NotRequired["capo_medialive.types.__string.__string"]
    """The IP address at the upstream system (the listener) that MediaLive (the caller) connects to."""
    srt_listener_port: NotRequired["capo_medialive.types.__string.__string"]
    """The port at the upstream system (the listener) that MediaLive (the caller) connects to."""
    stream_id: NotRequired["capo_medialive.types.__string.__string"]
    """The stream ID, if the upstream system uses this identifier."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SrtCallerSource:
    out: SrtCallerSource = {}  # type: ignore[typeddict-item]
    if data.get("decryption") is not None:
        import capo_medialive.types.srt_caller_decryption

        out["decryption"] = (
            capo_medialive.types.srt_caller_decryption._deserialize_json(
                data["decryption"]
            )
        )
    if data.get("minimumLatency") is not None:
        out["minimum_latency"] = data["minimumLatency"]
    if data.get("srtListenerAddress") is not None:
        out["srt_listener_address"] = data["srtListenerAddress"]
    if data.get("srtListenerPort") is not None:
        out["srt_listener_port"] = data["srtListenerPort"]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    return out
