"""Generated from Smithy shape ``com.amazonaws.databrew#DeleteRecipeVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.recipe_name
    import capo_databrew.types.recipe_version


class DeleteRecipeVersionRequest(TypedDict, closed=True):
    name: "capo_databrew.types.recipe_name.RecipeName"
    """<p>The name of the recipe.</p>"""
    recipe_version: "capo_databrew.types.recipe_version.RecipeVersion"
    """<p>The version of the recipe to be deleted. You can specify a numeric versions (<code>X.Y</code>) or <code>LATEST_WORKING</code>. <code>LATEST_PUBLISHED</code> is not supported.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRecipeVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRecipeVersionRequest:
    out: DeleteRecipeVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("RecipeVersion") is not None:
        out["recipe_version"] = data["RecipeVersion"]
    else:
        out["recipe_version"] = ""
    return out
