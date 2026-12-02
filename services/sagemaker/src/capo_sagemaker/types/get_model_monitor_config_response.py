"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetModelMonitorConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.evaluation_config
    import capo_sagemaker.types.model_monitor_config_arn
    import capo_sagemaker.types.model_monitor_config_name
    import capo_sagemaker.types.model_monitor_config_status
    import capo_sagemaker.types.model_monitor_config_status_reason
    import capo_sagemaker.types.model_monitor_config_version
    import capo_sagemaker.types.model_monitor_schedule_config
    import capo_sagemaker.types.monitoring_source
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class GetModelMonitorConfigResponse(TypedDict, closed=True):
    model_monitor_config_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_arn.ModelMonitorConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model monitor configuration.</p>"""
    model_monitor_config_name: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name.ModelMonitorConfigName"
    ]
    """<p>The name of the model monitor configuration.</p>"""
    monitoring_source: NotRequired[
        "capo_sagemaker.types.monitoring_source.MonitoringSource"
    ]
    """<p>The source that the model monitor configuration monitors.</p>"""
    evaluation_config: NotRequired[
        "capo_sagemaker.types.evaluation_config.EvaluationConfig"
    ]
    """<p>The evaluation monitoring settings. This field is present for an evaluation monitor.</p>"""
    schedule_config: NotRequired[
        "capo_sagemaker.types.model_monitor_schedule_config.ModelMonitorScheduleConfig"
    ]
    """<p>The schedule on which the model monitor configuration runs.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_monitor_config_status.ModelMonitorConfigStatus"
    ]
    """<p>The status of the model monitor configuration.</p>"""
    status_reason: NotRequired[
        "capo_sagemaker.types.model_monitor_config_status_reason.ModelMonitorConfigStatusReason"
    ]
    """<p>Details about the failure, if the status of the model monitor configuration is <code>Failed</code> or <code>DeleteFailed</code>.</p>"""
    version: NotRequired[
        "capo_sagemaker.types.model_monitor_config_version.ModelMonitorConfigVersion"
    ]
    """<p>The version of the model monitor configuration. The version increments each time you update the configuration, so you can trace results to the configuration that produced them.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses.</p>"""
    created_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model monitor configuration was created.</p>"""
    updated_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model monitor configuration was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetModelMonitorConfigResponse) -> dict:
    out: dict = {}
    if "model_monitor_config_arn" in value:
        out["ModelMonitorConfigArn"] = value["model_monitor_config_arn"]
    if "model_monitor_config_name" in value:
        out["ModelMonitorConfigName"] = value["model_monitor_config_name"]
    if "monitoring_source" in value:
        import capo_sagemaker.types.monitoring_source

        out["MonitoringSource"] = (
            capo_sagemaker.types.monitoring_source.serialize_aws_json_1_1(
                value["monitoring_source"]
            )
        )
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
    if "status" in value:
        import capo_sagemaker.types.model_monitor_config_status

        out["Status"] = (
            capo_sagemaker.types.model_monitor_config_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    if "version" in value:
        out["Version"] = value["version"]
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "created_at" in value:
        import capo_sagemaker.types.timestamp

        out["CreatedAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_sagemaker.types.timestamp

        out["UpdatedAt"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetModelMonitorConfigResponse:
    out: GetModelMonitorConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigArn") is not None:
        out["model_monitor_config_arn"] = data["ModelMonitorConfigArn"]
    if data.get("ModelMonitorConfigName") is not None:
        out["model_monitor_config_name"] = data["ModelMonitorConfigName"]
    if data.get("MonitoringSource") is not None:
        import capo_sagemaker.types.monitoring_source

        out["monitoring_source"] = (
            capo_sagemaker.types.monitoring_source.deserialize_aws_json_1_1(
                data["MonitoringSource"]
            )
        )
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
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_monitor_config_status

        out["status"] = (
            capo_sagemaker.types.model_monitor_config_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("CreatedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["created_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["updated_at"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
