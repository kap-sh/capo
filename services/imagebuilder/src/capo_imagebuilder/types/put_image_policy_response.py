"""Generated from Smithy shape ``com.amazonaws.imagebuilder#PutImagePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.non_empty_string


class PutImagePolicyResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    image_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image that this policy was applied to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutImagePolicyResponse:
    out: PutImagePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("imageArn") is not None:
        out["image_arn"] = data["imageArn"]
    return out
