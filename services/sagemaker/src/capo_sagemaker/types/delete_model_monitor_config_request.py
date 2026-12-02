"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteModelMonitorConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_name_or_arn


class DeleteModelMonitorConfigRequest(TypedDict, closed=True):
    model_monitor_config_name_or_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name_or_arn.ModelMonitorConfigNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:</p> <ul> <li> <p>The name of the model monitor configuration.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the model monitor configuration.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteModelMonitorConfigRequest) -> dict:
    out: dict = {}
    if "model_monitor_config_name_or_arn" in value:
        out["ModelMonitorConfigNameOrArn"] = value["model_monitor_config_name_or_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteModelMonitorConfigRequest:
    out: DeleteModelMonitorConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigNameOrArn") is not None:
        out["model_monitor_config_name_or_arn"] = data["ModelMonitorConfigNameOrArn"]
    return out
