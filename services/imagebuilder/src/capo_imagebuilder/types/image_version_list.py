"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_version

ImageVersionList: TypeAlias = list["capo_imagebuilder.types.image_version.ImageVersion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageVersionList:
    import capo_imagebuilder.types.image_version

    out: ImageVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.image_version._deserialize_json(item))
    return out
