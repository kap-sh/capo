"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetImageRecipeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_recipe_arn


class GetImageRecipeRequest(TypedDict, closed=True):
    image_recipe_arn: "capo_imagebuilder.types.image_recipe_arn.ImageRecipeArn"
    """<p>The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use the <code>x</code> wildcard in trailing version positions to retrieve the latest matching version, for example <code>x.x.x</code> or <code>1.x.x</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetImageRecipeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetImageRecipeRequest:
    out: GetImageRecipeRequest = {}  # type: ignore[typeddict-item]
    if data.get("imageRecipeArn") is not None:
        out["image_recipe_arn"] = data["imageRecipeArn"]
    else:
        out["image_recipe_arn"] = ""
    return out
