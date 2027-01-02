"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeploymentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_rollback_alarms
    import capo_sagemaker.types.rolling_deployment_policy
    import capo_sagemaker.types.wait_time_interval_in_seconds


class DeploymentConfiguration(TypedDict, closed=True):
    rolling_update_policy: NotRequired[
        "capo_sagemaker.types.rolling_deployment_policy.RollingDeploymentPolicy"
    ]
    """<p>The policy that SageMaker uses when updating the AMI versions of the cluster. </p>"""
    wait_interval_in_seconds: NotRequired[
        "capo_sagemaker.types.wait_time_interval_in_seconds.WaitTimeIntervalInSeconds"
    ]
    """<p>The duration in seconds that SageMaker waits before updating more instances in the cluster.</p>"""
    auto_rollback_configuration: NotRequired[
        "capo_sagemaker.types.auto_rollback_alarms.AutoRollbackAlarms"
    ]
    """<p>An array that contains the alarms that SageMaker monitors to know whether to roll back the AMI update.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentConfiguration) -> dict:
    out: dict = {}
    if "rolling_update_policy" in value:
        import capo_sagemaker.types.rolling_deployment_policy

        out["RollingUpdatePolicy"] = (
            capo_sagemaker.types.rolling_deployment_policy._serialize_aws_json_1_1(
                value["rolling_update_policy"]
            )
        )
    if "wait_interval_in_seconds" in value:
        out["WaitIntervalInSeconds"] = value["wait_interval_in_seconds"]
    if "auto_rollback_configuration" in value:
        import capo_sagemaker.types.auto_rollback_alarms

        out["AutoRollbackConfiguration"] = (
            capo_sagemaker.types.auto_rollback_alarms._serialize_aws_json_1_1(
                value["auto_rollback_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DeploymentConfiguration:
    out: DeploymentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RollingUpdatePolicy") is not None:
        import capo_sagemaker.types.rolling_deployment_policy

        out["rolling_update_policy"] = (
            capo_sagemaker.types.rolling_deployment_policy._deserialize_aws_json_1_1(
                data["RollingUpdatePolicy"]
            )
        )
    if data.get("WaitIntervalInSeconds") is not None:
        out["wait_interval_in_seconds"] = data["WaitIntervalInSeconds"]
    if data.get("AutoRollbackConfiguration") is not None:
        import capo_sagemaker.types.auto_rollback_alarms

        out["auto_rollback_configuration"] = (
            capo_sagemaker.types.auto_rollback_alarms._deserialize_aws_json_1_1(
                data["AutoRollbackConfiguration"]
            )
        )
    return out
