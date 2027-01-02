"""Generated from Smithy shape ``com.amazonaws.imagebuilder#PutImageRecipePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_recipe_arn
    import capo_imagebuilder.types.non_empty_string


class PutImageRecipePolicyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    image_recipe_arn: NotRequired[
        "capo_imagebuilder.types.image_recipe_arn.ImageRecipeArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image recipe that this policy was applied to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutImageRecipePolicyResponse:
    out: PutImageRecipePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("imageRecipeArn") is not None:
        out["image_recipe_arn"] = data["imageRecipeArn"]
    return out
