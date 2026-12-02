"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetModelMonitorExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_name_or_arn
    import capo_sagemaker.types.timestamp


class GetModelMonitorExecutionRequest(TypedDict, closed=True):
    model_monitor_config_name_or_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name_or_arn.ModelMonitorConfigNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:</p> <ul> <li> <p>The name of the model monitor configuration.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the model monitor configuration.</p> </li> </ul>"""
    scheduled_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution was scheduled to run.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetModelMonitorExecutionRequest) -> dict:
    out: dict = {}
    if "model_monitor_config_name_or_arn" in value:
        out["ModelMonitorConfigNameOrArn"] = value["model_monitor_config_name_or_arn"]
    if "scheduled_at" in value:
        import capo_sagemaker.types.timestamp

        out["ScheduledAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["scheduled_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetModelMonitorExecutionRequest:
    out: GetModelMonitorExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigNameOrArn") is not None:
        out["model_monitor_config_name_or_arn"] = data["ModelMonitorConfigNameOrArn"]
    if data.get("ScheduledAt") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["ScheduledAt"]
        )
    return out
