"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.image_arn


class UpdateImageResponse(TypedDict, closed=True):
    image_arn: NotRequired["capo_sagemaker.types.image_arn.ImageArn"]
    """<p>The ARN of the image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateImageResponse:
    out: UpdateImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    return out
