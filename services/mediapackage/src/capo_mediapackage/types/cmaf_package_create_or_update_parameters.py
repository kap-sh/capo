"""Generated from Smithy shape ``com.amazonaws.mediapackage#CmafPackageCreateOrUpdateParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__integer
    import capo_mediapackage.types.__list_of_hls_manifest_create_or_update_parameters
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.cmaf_encryption
    import capo_mediapackage.types.stream_selection


class CmafPackageCreateOrUpdateParameters(TypedDict, closed=True):
    encryption: NotRequired["capo_mediapackage.types.cmaf_encryption.CmafEncryption"]
    hls_manifests: NotRequired[
        "capo_mediapackage.types.__list_of_hls_manifest_create_or_update_parameters.__listOfHlsManifestCreateOrUpdateParameters"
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
def _serialize_json(value: CmafPackageCreateOrUpdateParameters) -> dict:
    out: dict = {}
    if "encryption" in value:
        import capo_mediapackage.types.cmaf_encryption

        out["encryption"] = capo_mediapackage.types.cmaf_encryption._serialize_json(
            value["encryption"]
        )
    if "hls_manifests" in value:
        import capo_mediapackage.types.__list_of_hls_manifest_create_or_update_parameters

        out["hlsManifests"] = (
            capo_mediapackage.types.__list_of_hls_manifest_create_or_update_parameters._serialize_json(
                value["hls_manifests"]
            )
        )
    if "segment_duration_seconds" in value:
        out["segmentDurationSeconds"] = value["segment_duration_seconds"]
    if "segment_prefix" in value:
        out["segmentPrefix"] = value["segment_prefix"]
    if "stream_selection" in value:
        import capo_mediapackage.types.stream_selection

        out["streamSelection"] = (
            capo_mediapackage.types.stream_selection._serialize_json(
                value["stream_selection"]
            )
        )
    return out
