"""Generated from Smithy shape ``com.amazonaws.medialive#HlsInputSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min0
    import capo_medialive.types.hls_scte35_source_type


class HlsInputSettings(TypedDict, closed=True):
    bandwidth: NotRequired["capo_medialive.types.__integer_min0.__integerMin0"]
    """When specified the HLS stream with the m3u8 BANDWIDTH that most closely matches this value will be chosen, otherwise the highest bandwidth stream in the m3u8 will be chosen. The bitrate is specified in bits per second, as in an HLS manifest."""
    buffer_segments: NotRequired["capo_medialive.types.__integer_min0.__integerMin0"]
    """When specified, reading of the HLS input will begin this many buffer segments from the end (most recently written segment). When not specified, the HLS input will begin with the first segment specified in the m3u8."""
    retries: NotRequired["capo_medialive.types.__integer_min0.__integerMin0"]
    """The number of consecutive times that attempts to read a manifest or segment must fail before the input is considered unavailable."""
    retry_interval: NotRequired["capo_medialive.types.__integer_min0.__integerMin0"]
    """The number of seconds between retries when an attempt to read a manifest or segment fails."""
    scte35_source: NotRequired[
        "capo_medialive.types.hls_scte35_source_type.HlsScte35SourceType"
    ]
    """Identifies the source for the SCTE-35 messages that MediaLive will ingest. Messages can be ingested from the content segments (in the stream) or from tags in the playlist (the HLS manifest). MediaLive ignores SCTE-35 information in the source that is not selected."""


# --- restJson1 ser/de ---
def _serialize_json(value: HlsInputSettings) -> dict:
    out: dict = {}
    if "bandwidth" in value:
        out["bandwidth"] = value["bandwidth"]
    if "buffer_segments" in value:
        out["bufferSegments"] = value["buffer_segments"]
    if "retries" in value:
        out["retries"] = value["retries"]
    if "retry_interval" in value:
        out["retryInterval"] = value["retry_interval"]
    if "scte35_source" in value:
        import capo_medialive.types.hls_scte35_source_type

        out["scte35Source"] = (
            capo_medialive.types.hls_scte35_source_type._serialize_json(
                value["scte35_source"]
            )
        )
    return out


def _deserialize_json(data: dict) -> HlsInputSettings:
    out: HlsInputSettings = {}  # type: ignore[typeddict-item]
    if data.get("bandwidth") is not None:
        out["bandwidth"] = data["bandwidth"]
    if data.get("bufferSegments") is not None:
        out["buffer_segments"] = data["bufferSegments"]
    if data.get("retries") is not None:
        out["retries"] = data["retries"]
    if data.get("retryInterval") is not None:
        out["retry_interval"] = data["retryInterval"]
    if data.get("scte35Source") is not None:
        import capo_medialive.types.hls_scte35_source_type

        out["scte35_source"] = (
            capo_medialive.types.hls_scte35_source_type._deserialize_json(
                data["scte35Source"]
            )
        )
    return out
