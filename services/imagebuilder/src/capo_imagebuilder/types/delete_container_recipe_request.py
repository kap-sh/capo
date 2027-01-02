"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteContainerRecipeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.container_recipe_arn


class DeleteContainerRecipeRequest(TypedDict, closed=True):
    container_recipe_arn: (
        "capo_imagebuilder.types.container_recipe_arn.ContainerRecipeArn"
    )
    """<p>The Amazon Resource Name (ARN) of the container recipe to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteContainerRecipeRequest) -> dict:
    out: dict = {}
    return out
