"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfMsSmoothAdditionalManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.ms_smooth_additional_manifest

__listOfMsSmoothAdditionalManifest: TypeAlias = list[
    "capo_mediaconvert.types.ms_smooth_additional_manifest.MsSmoothAdditionalManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMsSmoothAdditionalManifest) -> list:
    import capo_mediaconvert.types.ms_smooth_additional_manifest

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.ms_smooth_additional_manifest._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfMsSmoothAdditionalManifest:
    import capo_mediaconvert.types.ms_smooth_additional_manifest

    out: __listOfMsSmoothAdditionalManifest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.ms_smooth_additional_manifest._deserialize_json(
                item
            )
        )
    return out
