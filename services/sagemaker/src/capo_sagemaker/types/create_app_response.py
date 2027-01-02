"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_arn


class CreateAppResponse(TypedDict, closed=True):
    app_arn: NotRequired["capo_sagemaker.types.app_arn.AppArn"]
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAppResponse:
    out: CreateAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    return out
