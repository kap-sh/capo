"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeRecipeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.recipe


class DescribeRecipeResponse(TypedDict, closed=True):
    recipe: NotRequired["capo_personalize.types.recipe.Recipe"]
    """<p>An object that describes the recipe.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRecipeResponse:
    out: DescribeRecipeResponse = {}  # type: ignore[typeddict-item]
    if data.get("recipe") is not None:
        import capo_personalize.types.recipe

        out["recipe"] = capo_personalize.types.recipe._deserialize_aws_json_1_1(
            data["recipe"]
        )
    return out
