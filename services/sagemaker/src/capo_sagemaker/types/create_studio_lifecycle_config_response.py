"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateStudioLifecycleConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.studio_lifecycle_config_arn


class CreateStudioLifecycleConfigResponse(TypedDict, closed=True):
    studio_lifecycle_config_arn: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_arn.StudioLifecycleConfigArn"
    ]
    """<p>The ARN of your created Lifecycle Configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateStudioLifecycleConfigResponse:
    out: CreateStudioLifecycleConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("StudioLifecycleConfigArn") is not None:
        out["studio_lifecycle_config_arn"] = data["StudioLifecycleConfigArn"]
    return out
