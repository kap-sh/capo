"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ContainerRecipeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.container_recipe_summary

ContainerRecipeSummaryList: TypeAlias = list[
    "capo_imagebuilder.types.container_recipe_summary.ContainerRecipeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContainerRecipeSummaryList:
    import capo_imagebuilder.types.container_recipe_summary

    out: ContainerRecipeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.container_recipe_summary._deserialize_json(item)
        )
    return out
