"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetContainerRecipeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.container_recipe
    import capo_imagebuilder.types.latest_version_references
    import capo_imagebuilder.types.non_empty_string


class GetContainerRecipeResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    container_recipe: NotRequired[
        "capo_imagebuilder.types.container_recipe.ContainerRecipe"
    ]
    """<p>The container recipe object that is returned.</p>"""
    latest_version_references: NotRequired[
        "capo_imagebuilder.types.latest_version_references.LatestVersionReferences"
    ]
    """<p>A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContainerRecipeResponse:
    out: GetContainerRecipeResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("containerRecipe") is not None:
        import capo_imagebuilder.types.container_recipe

        out["container_recipe"] = (
            capo_imagebuilder.types.container_recipe._deserialize_json(
                data["containerRecipe"]
            )
        )
    if data.get("latestVersionReferences") is not None:
        import capo_imagebuilder.types.latest_version_references

        out["latest_version_references"] = (
            capo_imagebuilder.types.latest_version_references._deserialize_json(
                data["latestVersionReferences"]
            )
        )
    return out
