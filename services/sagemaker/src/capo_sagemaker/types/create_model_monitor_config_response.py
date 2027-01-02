"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateModelMonitorConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_arn


class CreateModelMonitorConfigResponse(TypedDict, closed=True):
    model_monitor_config_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_arn.ModelMonitorConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model monitor configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateModelMonitorConfigResponse:
    out: CreateModelMonitorConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigArn") is not None:
        out["model_monitor_config_arn"] = data["ModelMonitorConfigArn"]
    return out
