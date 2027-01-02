"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#CreateDashManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.create_dash_manifest_configuration

CreateDashManifests: TypeAlias = list[
    "capo_mediapackagev2.types.create_dash_manifest_configuration.CreateDashManifestConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDashManifests) -> list:
    import capo_mediapackagev2.types.create_dash_manifest_configuration

    out: list = []
    for item in value:
        out.append(
            capo_mediapackagev2.types.create_dash_manifest_configuration._serialize_json(
                item
            )
        )
    return out
