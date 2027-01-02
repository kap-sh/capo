"""Generated from Smithy shape ``com.amazonaws.medialive#SrtListenerSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__string
    import capo_medialive.types.srt_listener_decryption_request


class SrtListenerSettingsRequest(TypedDict, closed=True):
    decryption: NotRequired[
        "capo_medialive.types.srt_listener_decryption_request.SrtListenerDecryptionRequest"
    ]
    minimum_latency: NotRequired["capo_medialive.types.__integer.__integer"]
    """Required. The preferred latency in milliseconds for packet loss and recovery. Range 120-15000."""
    stream_id: NotRequired["capo_medialive.types.__string.__string"]
    """Optional. The stream ID if the upstream system uses this identifier."""


# --- restJson1 ser/de ---
def _serialize_json(value: SrtListenerSettingsRequest) -> dict:
    out: dict = {}
    if "decryption" in value:
        import capo_medialive.types.srt_listener_decryption_request

        out["decryption"] = (
            capo_medialive.types.srt_listener_decryption_request._serialize_json(
                value["decryption"]
            )
        )
    if "minimum_latency" in value:
        out["minimumLatency"] = value["minimum_latency"]
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    return out
