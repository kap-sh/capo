"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CreateComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.client_token
    import capo_imagebuilder.types.component_build_version_arn
    import capo_imagebuilder.types.latest_version_references
    import capo_imagebuilder.types.non_empty_string


class CreateComponentResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    client_token: NotRequired["capo_imagebuilder.types.client_token.ClientToken"]
    """<p>The client token that uniquely identifies the request.</p>"""
    component_build_version_arn: NotRequired[
        "capo_imagebuilder.types.component_build_version_arn.ComponentBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the component that the request created.</p>"""
    latest_version_references: NotRequired[
        "capo_imagebuilder.types.latest_version_references.LatestVersionReferences"
    ]
    """<p>A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateComponentResponse:
    out: CreateComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("componentBuildVersionArn") is not None:
        out["component_build_version_arn"] = data["componentBuildVersionArn"]
    if data.get("latestVersionReferences") is not None:
        import capo_imagebuilder.types.latest_version_references

        out["latest_version_references"] = (
            capo_imagebuilder.types.latest_version_references._deserialize_json(
                data["latestVersionReferences"]
            )
        )
    return out
