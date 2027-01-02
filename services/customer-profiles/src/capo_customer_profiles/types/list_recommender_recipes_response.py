"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListRecommenderRecipesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.recommender_recipes_list
    import capo_customer_profiles.types.token


class ListRecommenderRecipesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>A token to retrieve the next page of results. Null if there are no more results to retrieve.</p>"""
    recommender_recipes: NotRequired[
        "capo_customer_profiles.types.recommender_recipes_list.RecommenderRecipesList"
    ]
    """<p>A list of available recommender recipes and their properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommenderRecipesResponse:
    out: ListRecommenderRecipesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RecommenderRecipes") is not None:
        import capo_customer_profiles.types.recommender_recipes_list

        out["recommender_recipes"] = (
            capo_customer_profiles.types.recommender_recipes_list._deserialize_json(
                data["RecommenderRecipes"]
            )
        )
    return out
