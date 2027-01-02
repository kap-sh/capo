"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentRollingUpdatePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_capacity_size
    import capo_sagemaker.types.maximum_execution_timeout_in_seconds
    import capo_sagemaker.types.wait_interval_in_seconds


class InferenceComponentRollingUpdatePolicy(TypedDict, closed=True):
    maximum_batch_size: NotRequired[
        "capo_sagemaker.types.inference_component_capacity_size.InferenceComponentCapacitySize"
    ]
    """<p>The batch size for each rolling step in the deployment process. For each step, SageMaker AI provisions capacity on the new endpoint fleet, routes traffic to that fleet, and terminates capacity on the old endpoint fleet. The value must be between 5% to 50% of the copy count of the inference component.</p>"""
    wait_interval_in_seconds: NotRequired[
        "capo_sagemaker.types.wait_interval_in_seconds.WaitIntervalInSeconds"
    ]
    """<p>The length of the baking period, during which SageMaker AI monitors alarms for each batch on the new fleet.</p>"""
    maximum_execution_timeout_in_seconds: NotRequired[
        "capo_sagemaker.types.maximum_execution_timeout_in_seconds.MaximumExecutionTimeoutInSeconds"
    ]
    """<p>The time limit for the total deployment. Exceeding this limit causes a timeout.</p>"""
    rollback_maximum_batch_size: NotRequired[
        "capo_sagemaker.types.inference_component_capacity_size.InferenceComponentCapacitySize"
    ]
    """<p>The batch size for a rollback to the old endpoint fleet. If this field is absent, the value is set to the default, which is 100% of the total capacity. When the default is used, SageMaker AI provisions the entire capacity of the old fleet at once during rollback.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceComponentRollingUpdatePolicy) -> dict:
    out: dict = {}
    if "maximum_batch_size" in value:
        import capo_sagemaker.types.inference_component_capacity_size

        out["MaximumBatchSize"] = (
            capo_sagemaker.types.inference_component_capacity_size._serialize_aws_json_1_1(
                value["maximum_batch_size"]
            )
        )
    if "wait_interval_in_seconds" in value:
        out["WaitIntervalInSeconds"] = value["wait_interval_in_seconds"]
    if "maximum_execution_timeout_in_seconds" in value:
        out["MaximumExecutionTimeoutInSeconds"] = value[
            "maximum_execution_timeout_in_seconds"
        ]
    if "rollback_maximum_batch_size" in value:
        import capo_sagemaker.types.inference_component_capacity_size

        out["RollbackMaximumBatchSize"] = (
            capo_sagemaker.types.inference_component_capacity_size._serialize_aws_json_1_1(
                value["rollback_maximum_batch_size"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentRollingUpdatePolicy:
    out: InferenceComponentRollingUpdatePolicy = {}  # type: ignore[typeddict-item]
    if data.get("MaximumBatchSize") is not None:
        import capo_sagemaker.types.inference_component_capacity_size

        out["maximum_batch_size"] = (
            capo_sagemaker.types.inference_component_capacity_size._deserialize_aws_json_1_1(
                data["MaximumBatchSize"]
            )
        )
    if data.get("WaitIntervalInSeconds") is not None:
        out["wait_interval_in_seconds"] = data["WaitIntervalInSeconds"]
    if data.get("MaximumExecutionTimeoutInSeconds") is not None:
        out["maximum_execution_timeout_in_seconds"] = data[
            "MaximumExecutionTimeoutInSeconds"
        ]
    if data.get("RollbackMaximumBatchSize") is not None:
        import capo_sagemaker.types.inference_component_capacity_size

        out["rollback_maximum_batch_size"] = (
            capo_sagemaker.types.inference_component_capacity_size._deserialize_aws_json_1_1(
                data["RollbackMaximumBatchSize"]
            )
        )
    return out
