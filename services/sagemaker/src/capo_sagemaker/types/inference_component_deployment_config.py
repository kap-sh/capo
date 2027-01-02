"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentDeploymentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_rollback_config
    import capo_sagemaker.types.inference_component_rolling_update_policy


class InferenceComponentDeploymentConfig(TypedDict, closed=True):
    rolling_update_policy: NotRequired[
        "capo_sagemaker.types.inference_component_rolling_update_policy.InferenceComponentRollingUpdatePolicy"
    ]
    """<p>Specifies a rolling deployment strategy for updating a SageMaker AI endpoint.</p>"""
    auto_rollback_configuration: NotRequired[
        "capo_sagemaker.types.auto_rollback_config.AutoRollbackConfig"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceComponentDeploymentConfig) -> dict:
    out: dict = {}
    if "rolling_update_policy" in value:
        import capo_sagemaker.types.inference_component_rolling_update_policy

        out["RollingUpdatePolicy"] = (
            capo_sagemaker.types.inference_component_rolling_update_policy._serialize_aws_json_1_1(
                value["rolling_update_policy"]
            )
        )
    if "auto_rollback_configuration" in value:
        import capo_sagemaker.types.auto_rollback_config

        out["AutoRollbackConfiguration"] = (
            capo_sagemaker.types.auto_rollback_config._serialize_aws_json_1_1(
                value["auto_rollback_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentDeploymentConfig:
    out: InferenceComponentDeploymentConfig = {}  # type: ignore[typeddict-item]
    if data.get("RollingUpdatePolicy") is not None:
        import capo_sagemaker.types.inference_component_rolling_update_policy

        out["rolling_update_policy"] = (
            capo_sagemaker.types.inference_component_rolling_update_policy._deserialize_aws_json_1_1(
                data["RollingUpdatePolicy"]
            )
        )
    if data.get("AutoRollbackConfiguration") is not None:
        import capo_sagemaker.types.auto_rollback_config

        out["auto_rollback_configuration"] = (
            capo_sagemaker.types.auto_rollback_config._deserialize_aws_json_1_1(
                data["AutoRollbackConfiguration"]
            )
        )
    return out
