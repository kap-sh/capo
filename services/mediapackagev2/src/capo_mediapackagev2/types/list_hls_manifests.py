"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListHlsManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.list_hls_manifest_configuration

ListHlsManifests: TypeAlias = list[
    "capo_mediapackagev2.types.list_hls_manifest_configuration.ListHlsManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListHlsManifests:
    import capo_mediapackagev2.types.list_hls_manifest_configuration

    out: ListHlsManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.list_hls_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
