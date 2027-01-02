"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateAppImageConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_image_config_arn


class CreateAppImageConfigResponse(TypedDict, closed=True):
    app_image_config_arn: NotRequired[
        "capo_sagemaker.types.app_image_config_arn.AppImageConfigArn"
    ]
    """<p>The ARN of the AppImageConfig.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAppImageConfigResponse:
    out: CreateAppImageConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppImageConfigArn") is not None:
        out["app_image_config_arn"] = data["AppImageConfigArn"]
    return out
