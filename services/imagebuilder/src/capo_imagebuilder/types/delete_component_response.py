"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_build_version_arn
    import capo_imagebuilder.types.non_empty_string


class DeleteComponentResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    component_build_version_arn: NotRequired[
        "capo_imagebuilder.types.component_build_version_arn.ComponentBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the component build version that this request deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteComponentResponse:
    out: DeleteComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("componentBuildVersionArn") is not None:
        out["component_build_version_arn"] = data["componentBuildVersionArn"]
    return out
