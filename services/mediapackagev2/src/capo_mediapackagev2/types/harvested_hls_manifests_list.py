"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#HarvestedHlsManifestsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.harvested_hls_manifest

HarvestedHlsManifestsList: TypeAlias = list[
    "capo_mediapackagev2.types.harvested_hls_manifest.HarvestedHlsManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarvestedHlsManifestsList) -> list:
    import capo_mediapackagev2.types.harvested_hls_manifest

    out: list = []
    for item in value:
        out.append(
            capo_mediapackagev2.types.harvested_hls_manifest._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> HarvestedHlsManifestsList:
    import capo_mediapackagev2.types.harvested_hls_manifest

    out: HarvestedHlsManifestsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.harvested_hls_manifest._deserialize_json(item)
        )
    return out
