"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CreateContainerRecipeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.client_token
    import capo_imagebuilder.types.container_recipe_arn
    import capo_imagebuilder.types.latest_version_references
    import capo_imagebuilder.types.non_empty_string


class CreateContainerRecipeResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    client_token: NotRequired["capo_imagebuilder.types.client_token.ClientToken"]
    """<p>The client token that uniquely identifies the request.</p>"""
    container_recipe_arn: NotRequired[
        "capo_imagebuilder.types.container_recipe_arn.ContainerRecipeArn"
    ]
    """<p>Returns the Amazon Resource Name (ARN) of the container recipe that the request created.</p>"""
    latest_version_references: NotRequired[
        "capo_imagebuilder.types.latest_version_references.LatestVersionReferences"
    ]
    """<p>A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContainerRecipeResponse:
    out: CreateContainerRecipeResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("containerRecipeArn") is not None:
        out["container_recipe_arn"] = data["containerRecipeArn"]
    if data.get("latestVersionReferences") is not None:
        import capo_imagebuilder.types.latest_version_references

        out["latest_version_references"] = (
            capo_imagebuilder.types.latest_version_references._deserialize_json(
                data["latestVersionReferences"]
            )
        )
    return out
