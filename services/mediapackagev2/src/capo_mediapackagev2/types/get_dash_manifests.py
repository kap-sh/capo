"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#GetDashManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.get_dash_manifest_configuration

GetDashManifests: TypeAlias = list[
    "capo_mediapackagev2.types.get_dash_manifest_configuration.GetDashManifestConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetDashManifests:
    import capo_mediapackagev2.types.get_dash_manifest_configuration

    out: GetDashManifests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.get_dash_manifest_configuration._deserialize_json(
                item
            )
        )
    return out
