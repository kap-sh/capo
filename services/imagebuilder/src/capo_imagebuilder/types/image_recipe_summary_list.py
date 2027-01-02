"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageRecipeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_recipe_summary

ImageRecipeSummaryList: TypeAlias = list[
    "capo_imagebuilder.types.image_recipe_summary.ImageRecipeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageRecipeSummaryList:
    import capo_imagebuilder.types.image_recipe_summary

    out: ImageRecipeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.image_recipe_summary._deserialize_json(item))
    return out
