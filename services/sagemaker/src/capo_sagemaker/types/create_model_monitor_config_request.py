"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateModelMonitorConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.evaluation_config
    import capo_sagemaker.types.model_monitor_client_token
    import capo_sagemaker.types.model_monitor_config_name
    import capo_sagemaker.types.model_monitor_schedule_config
    import capo_sagemaker.types.monitoring_source
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.tag_list


class CreateModelMonitorConfigRequest(TypedDict, closed=True):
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
    """<p>The evaluation monitoring settings. Specify <code>EvaluationConfig</code>.</p>"""
    schedule_config: NotRequired[
        "capo_sagemaker.types.model_monitor_schedule_config.ModelMonitorScheduleConfig"
    ]
    """<p>The schedule on which the model monitor configuration runs.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>A list of key-value pairs to apply to the model monitor configuration. For information about tagging, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html">Tagging Amazon Web Services resources</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    client_token: NotRequired[
        "capo_sagemaker.types.model_monitor_client_token.ModelMonitorClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, you get the result of the original request and no error.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateModelMonitorConfigRequest) -> dict:
    out: dict = {}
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
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateModelMonitorConfigRequest:
    out: CreateModelMonitorConfigRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
