"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImagePackageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_package

ImagePackageList: TypeAlias = list["capo_imagebuilder.types.image_package.ImagePackage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImagePackageList:
    import capo_imagebuilder.types.image_package

    out: ImagePackageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.image_package._deserialize_json(item))
    return out
