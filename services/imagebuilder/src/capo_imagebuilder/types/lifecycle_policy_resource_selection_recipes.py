"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicyResourceSelectionRecipes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe

LifecyclePolicyResourceSelectionRecipes: TypeAlias = list[
    "capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe.LifecyclePolicyResourceSelectionRecipe"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LifecyclePolicyResourceSelectionRecipes) -> list:
    import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> LifecyclePolicyResourceSelectionRecipes:
    import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe

    out: LifecyclePolicyResourceSelectionRecipes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.lifecycle_policy_resource_selection_recipe._deserialize_json(
                item
            )
        )
    return out
