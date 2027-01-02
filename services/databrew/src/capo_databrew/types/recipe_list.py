"""Generated from Smithy shape ``com.amazonaws.databrew#RecipeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.recipe

RecipeList: TypeAlias = list["capo_databrew.types.recipe.Recipe"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecipeList:
    import capo_databrew.types.recipe

    out: RecipeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.recipe._deserialize_json(item))
    return out
