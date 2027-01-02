"""Generated from Smithy shape ``com.amazonaws.sagemaker#ScheduledUpdateConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cron_schedule_expression
    import capo_sagemaker.types.deployment_configuration


class ScheduledUpdateConfig(TypedDict, closed=True):
    schedule_expression: NotRequired[
        "capo_sagemaker.types.cron_schedule_expression.CronScheduleExpression"
    ]
    """<p>A cron expression that specifies the schedule that SageMaker follows when updating the AMI.</p>"""
    deployment_config: NotRequired[
        "capo_sagemaker.types.deployment_configuration.DeploymentConfiguration"
    ]
    """<p>The configuration to use when updating the AMI versions.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScheduledUpdateConfig) -> dict:
    out: dict = {}
    if "schedule_expression" in value:
        out["ScheduleExpression"] = value["schedule_expression"]
    if "deployment_config" in value:
        import capo_sagemaker.types.deployment_configuration

        out["DeploymentConfig"] = (
            capo_sagemaker.types.deployment_configuration._serialize_aws_json_1_1(
                value["deployment_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ScheduledUpdateConfig:
    out: ScheduledUpdateConfig = {}  # type: ignore[typeddict-item]
    if data.get("ScheduleExpression") is not None:
        out["schedule_expression"] = data["ScheduleExpression"]
    if data.get("DeploymentConfig") is not None:
        import capo_sagemaker.types.deployment_configuration

        out["deployment_config"] = (
            capo_sagemaker.types.deployment_configuration._deserialize_aws_json_1_1(
                data["DeploymentConfig"]
            )
        )
    return out
