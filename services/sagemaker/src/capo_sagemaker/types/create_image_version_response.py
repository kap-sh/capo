"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateImageVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.image_version_arn


class CreateImageVersionResponse(TypedDict, closed=True):
    image_version_arn: NotRequired[
        "capo_sagemaker.types.image_version_arn.ImageVersionArn"
    ]
    """<p>The ARN of the image version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateImageVersionResponse:
    out: CreateImageVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImageVersionArn") is not None:
        out["image_version_arn"] = data["ImageVersionArn"]
    return out
