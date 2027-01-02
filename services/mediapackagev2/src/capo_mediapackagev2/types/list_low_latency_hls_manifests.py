"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListLowLatencyHlsManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.list_low_latency_hls_manifest_configuration

ListLowLatencyHlsManifests: TypeAlias = list[
    "capo_mediapackagev2.types.list_low_latency_hls_manifest_configuration.ListLowLatencyHlsManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListLowLatencyHlsManifests:
    import capo_mediapackagev2.types.list_low_latency_hls_manifest_configuration

    out: ListLowLatencyHlsManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.list_low_latency_hls_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
