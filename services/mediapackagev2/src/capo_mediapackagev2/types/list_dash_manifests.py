"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListDashManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.list_dash_manifest_configuration

ListDashManifests: TypeAlias = list[
    "capo_mediapackagev2.types.list_dash_manifest_configuration.ListDashManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListDashManifests:
    import capo_mediapackagev2.types.list_dash_manifest_configuration

    out: ListDashManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.list_dash_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
