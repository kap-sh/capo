"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#CreateMssManifests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.create_mss_manifest_configuration

CreateMssManifests: TypeAlias = list[
    "capo_mediapackagev2.types.create_mss_manifest_configuration.CreateMssManifestConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMssManifests) -> list:
    import capo_mediapackagev2.types.create_mss_manifest_configuration

    out: list = []
    for item in value:
        out.append(
            capo_mediapackagev2.types.create_mss_manifest_configuration._serialize_json(
                item
            )
        )
    return out
