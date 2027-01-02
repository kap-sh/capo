"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfCmafAdditionalManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.cmaf_additional_manifest

__listOfCmafAdditionalManifest: TypeAlias = list[
    "capo_mediaconvert.types.cmaf_additional_manifest.CmafAdditionalManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfCmafAdditionalManifest) -> list:
    import capo_mediaconvert.types.cmaf_additional_manifest

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.cmaf_additional_manifest._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfCmafAdditionalManifest:
    import capo_mediaconvert.types.cmaf_additional_manifest

    out: __listOfCmafAdditionalManifest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.cmaf_additional_manifest._deserialize_json(item)
        )
    return out
