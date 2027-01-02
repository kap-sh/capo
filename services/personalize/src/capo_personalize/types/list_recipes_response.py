"""Generated from Smithy shape ``com.amazonaws.personalize#ListRecipesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.next_token
    import capo_personalize.types.recipes


class ListRecipesResponse(TypedDict, closed=True):
    recipes: NotRequired["capo_personalize.types.recipes.Recipes"]
    """<p>The list of available recipes.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of recipes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRecipesResponse:
    out: ListRecipesResponse = {}  # type: ignore[typeddict-item]
    if data.get("recipes") is not None:
        import capo_personalize.types.recipes

        out["recipes"] = capo_personalize.types.recipes._deserialize_aws_json_1_1(
            data["recipes"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
