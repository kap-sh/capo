"""Generated from Smithy shape ``com.amazonaws.personalize#AutoMLResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class AutoMLResult(TypedDict, closed=True):
    best_recipe_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the best recipe.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoMLResult:
    out: AutoMLResult = {}  # type: ignore[typeddict-item]
    if data.get("bestRecipeArn") is not None:
        out["best_recipe_arn"] = data["bestRecipeArn"]
    return out
