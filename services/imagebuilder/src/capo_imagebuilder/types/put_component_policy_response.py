"""Generated from Smithy shape ``com.amazonaws.imagebuilder#PutComponentPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_build_version_arn
    import capo_imagebuilder.types.non_empty_string


class PutComponentPolicyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    component_arn: NotRequired[
        "capo_imagebuilder.types.component_build_version_arn.ComponentBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the component that this policy was applied to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutComponentPolicyResponse:
    out: PutComponentPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("componentArn") is not None:
        out["component_arn"] = data["componentArn"]
    return out
