"""Generated from Smithy shape ``com.amazonaws.mediapackage#CmafPackage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__integer
    import capo_mediapackage.types.__list_of_hls_manifest
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.cmaf_encryption
    import capo_mediapackage.types.stream_selection


class CmafPackage(TypedDict, closed=True):
    encryption: NotRequired["capo_mediapackage.types.cmaf_encryption.CmafEncryption"]
    hls_manifests: NotRequired[
        "capo_mediapackage.types.__list_of_hls_manifest.__listOfHlsManifest"
    ]
    """A list of HLS manifest configurations"""
    segment_duration_seconds: NotRequired["capo_mediapackage.types.__integer.__integer"]
    """Duration (in seconds) of each segment. Actual segments will be rounded to the nearest multiple of the source segment duration."""
    segment_prefix: NotRequired["capo_mediapackage.types.__string.__string"]
    """An optional custom string that is prepended to the name of each segment. If not specified, it defaults to the ChannelId."""
    stream_selection: NotRequired[
        "capo_mediapackage.types.stream_selection.StreamSelection"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CmafPackage:
    out: CmafPackage = {}  # type: ignore[typeddict-item]
    if data.get("encryption") is not None:
        import capo_mediapackage.types.cmaf_encryption

        out["encryption"] = capo_mediapackage.types.cmaf_encryption._deserialize_json(
            data["encryption"]
        )
    if data.get("hlsManifests") is not None:
        import capo_mediapackage.types.__list_of_hls_manifest

        out["hls_manifests"] = (
            capo_mediapackage.types.__list_of_hls_manifest._deserialize_json(
                data["hlsManifests"]
            )
        )
    if data.get("segmentDurationSeconds") is not None:
        out["segment_duration_seconds"] = data["segmentDurationSeconds"]
    if data.get("segmentPrefix") is not None:
        out["segment_prefix"] = data["segmentPrefix"]
    if data.get("streamSelection") is not None:
        import capo_mediapackage.types.stream_selection

        out["stream_selection"] = (
            capo_mediapackage.types.stream_selection._deserialize_json(
                data["streamSelection"]
            )
        )
    return out
