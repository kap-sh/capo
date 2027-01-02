"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_arn
    import capo_sagemaker.types.model_monitor_config_name
    import capo_sagemaker.types.model_monitor_config_status
    import capo_sagemaker.types.model_monitor_target
    import capo_sagemaker.types.timestamp


class ModelMonitorConfigSummary(TypedDict, closed=True):
    model_monitor_config_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_arn.ModelMonitorConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model monitor configuration.</p>"""
    model_monitor_config_name: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name.ModelMonitorConfigName"
    ]
    """<p>The name of the model monitor configuration.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_monitor_config_status.ModelMonitorConfigStatus"
    ]
    """<p>The status of the model monitor configuration.</p>"""
    target: NotRequired["capo_sagemaker.types.model_monitor_target.ModelMonitorTarget"]
    """<p>The target that the model monitor configuration is attached to.</p>"""
    created_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model monitor configuration was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelMonitorConfigSummary:
    out: ModelMonitorConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigArn") is not None:
        out["model_monitor_config_arn"] = data["ModelMonitorConfigArn"]
    if data.get("ModelMonitorConfigName") is not None:
        out["model_monitor_config_name"] = data["ModelMonitorConfigName"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_monitor_config_status

        out["status"] = (
            capo_sagemaker.types.model_monitor_config_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Target") is not None:
        import capo_sagemaker.types.model_monitor_target

        out["target"] = (
            capo_sagemaker.types.model_monitor_target._deserialize_aws_json_1_1(
                data["Target"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["created_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    return out
