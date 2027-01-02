"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_summary

ImageSummaryList: TypeAlias = list["capo_imagebuilder.types.image_summary.ImageSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageSummaryList:
    import capo_imagebuilder.types.image_summary

    out: ImageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.image_summary._deserialize_json(item))
    return out
