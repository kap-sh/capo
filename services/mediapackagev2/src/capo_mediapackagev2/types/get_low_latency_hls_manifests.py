"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#GetLowLatencyHlsManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.get_low_latency_hls_manifest_configuration

GetLowLatencyHlsManifests: TypeAlias = list[
    "capo_mediapackagev2.types.get_low_latency_hls_manifest_configuration.GetLowLatencyHlsManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetLowLatencyHlsManifests:
    import capo_mediapackagev2.types.get_low_latency_hls_manifest_configuration

    out: GetLowLatencyHlsManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.get_low_latency_hls_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
