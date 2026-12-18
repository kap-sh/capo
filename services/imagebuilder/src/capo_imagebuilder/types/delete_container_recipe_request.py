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
def serialize_json(value: DeleteContainerRecipeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteContainerRecipeRequest:
    out: DeleteContainerRecipeRequest = {}  # type: ignore[typeddict-item]
    if data.get("containerRecipeArn") is not None:
        out["container_recipe_arn"] = data["containerRecipeArn"]
    else:
        out["container_recipe_arn"] = ""
    return out
