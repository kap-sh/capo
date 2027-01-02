"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfDashAdditionalManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.dash_additional_manifest

__listOfDashAdditionalManifest: TypeAlias = list[
    "capo_mediaconvert.types.dash_additional_manifest.DashAdditionalManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfDashAdditionalManifest) -> list:
    import capo_mediaconvert.types.dash_additional_manifest

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.dash_additional_manifest._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfDashAdditionalManifest:
    import capo_mediaconvert.types.dash_additional_manifest

    out: __listOfDashAdditionalManifest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.dash_additional_manifest._deserialize_json(item)
        )
    return out
