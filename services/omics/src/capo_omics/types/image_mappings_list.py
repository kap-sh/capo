"""Generated from Smithy shape ``com.amazonaws.omics#ImageMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.image_mapping

ImageMappingsList: TypeAlias = list["capo_omics.types.image_mapping.ImageMapping"]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageMappingsList) -> list:
    import capo_omics.types.image_mapping

    out: list = []
    for item in value:
        out.append(capo_omics.types.image_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ImageMappingsList:
    import capo_omics.types.image_mapping

    out: ImageMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.image_mapping._deserialize_json(item))
    return out
