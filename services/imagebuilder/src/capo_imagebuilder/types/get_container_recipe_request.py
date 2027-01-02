"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetContainerRecipeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.container_recipe_arn


class GetContainerRecipeRequest(TypedDict, closed=True):
    container_recipe_arn: (
        "capo_imagebuilder.types.container_recipe_arn.ContainerRecipeArn"
    )
    """<p>The Amazon Resource Name (ARN) of the container recipe to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetContainerRecipeRequest) -> dict:
    out: dict = {}
    return out
