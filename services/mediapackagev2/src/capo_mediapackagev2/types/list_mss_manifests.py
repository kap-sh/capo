"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListMssManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.list_mss_manifest_configuration

ListMssManifests: TypeAlias = list[
    "capo_mediapackagev2.types.list_mss_manifest_configuration.ListMssManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListMssManifests:
    import capo_mediapackagev2.types.list_mss_manifest_configuration

    out: ListMssManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.list_mss_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
