"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateModelMonitorConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.evaluation_config
    import capo_sagemaker.types.model_monitor_client_token
    import capo_sagemaker.types.model_monitor_config_name_or_arn
    import capo_sagemaker.types.model_monitor_schedule_config
    import capo_sagemaker.types.role_arn


class UpdateModelMonitorConfigRequest(TypedDict, closed=True):
    model_monitor_config_name_or_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name_or_arn.ModelMonitorConfigNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:</p> <ul> <li> <p>The name of the model monitor configuration.</p> </li> <li> <p>The Amazon Resource Name (ARN) of the model monitor configuration.</p> </li> </ul>"""
    evaluation_config: NotRequired[
        "capo_sagemaker.types.evaluation_config.EvaluationConfig"
    ]
    """<p>The evaluation monitoring settings. The settings that you specify replace the current evaluation settings. If you omit this parameter, the current value doesn't change.</p>"""
    schedule_config: NotRequired[
        "capo_sagemaker.types.model_monitor_schedule_config.ModelMonitorScheduleConfig"
    ]
    """<p>The schedule on which the model monitor configuration runs. If you omit this parameter, the current value doesn't change.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses. If you omit this parameter, the current value doesn't change.</p>"""
    enabled: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Specifies whether the model monitor configuration is enabled. Use this parameter to pause or resume the configuration.</p> <ul> <li> <p> <code>true</code> - Resume the configuration. The status becomes <code>Active</code>, and the configuration runs on its schedule.</p> </li> <li> <p> <code>false</code> - Pause the configuration. The status becomes <code>Inactive</code>. The configuration keeps its schedule but doesn't run.</p> </li> </ul> <p>If you omit this parameter, the configuration stays enabled or disabled as it is. You can enable or disable a configuration only when its status is <code>Active</code> or <code>Inactive</code>. Otherwise, you get a <code>ConflictException</code>.</p>"""
    client_token: NotRequired[
        "capo_sagemaker.types.model_monitor_client_token.ModelMonitorClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, you get the result of the original request and no error.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateModelMonitorConfigRequest) -> dict:
    out: dict = {}
    if "model_monitor_config_name_or_arn" in value:
        out["ModelMonitorConfigNameOrArn"] = value["model_monitor_config_name_or_arn"]
    if "evaluation_config" in value:
        import capo_sagemaker.types.evaluation_config

        out["EvaluationConfig"] = (
            capo_sagemaker.types.evaluation_config.serialize_aws_json_1_1(
                value["evaluation_config"]
            )
        )
    if "schedule_config" in value:
        import capo_sagemaker.types.model_monitor_schedule_config

        out["ScheduleConfig"] = (
            capo_sagemaker.types.model_monitor_schedule_config.serialize_aws_json_1_1(
                value["schedule_config"]
            )
        )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateModelMonitorConfigRequest:
    out: UpdateModelMonitorConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigNameOrArn") is not None:
        out["model_monitor_config_name_or_arn"] = data["ModelMonitorConfigNameOrArn"]
    if data.get("EvaluationConfig") is not None:
        import capo_sagemaker.types.evaluation_config

        out["evaluation_config"] = (
            capo_sagemaker.types.evaluation_config.deserialize_aws_json_1_1(
                data["EvaluationConfig"]
            )
        )
    if data.get("ScheduleConfig") is not None:
        import capo_sagemaker.types.model_monitor_schedule_config

        out["schedule_config"] = (
            capo_sagemaker.types.model_monitor_schedule_config.deserialize_aws_json_1_1(
                data["ScheduleConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
