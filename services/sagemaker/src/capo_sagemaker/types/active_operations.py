"""Generated from Smithy shape ``com.amazonaws.sagemaker#ActiveOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.active_cluster_operation_count
    import capo_sagemaker.types.active_cluster_operation_name

ActiveOperations: TypeAlias = dict[
    "capo_sagemaker.types.active_cluster_operation_name.ActiveClusterOperationName",
    "capo_sagemaker.types.active_cluster_operation_count.ActiveClusterOperationCount",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActiveOperations:
    out: ActiveOperations = {}
    for key, value in data.items():
        import capo_sagemaker.types.active_cluster_operation_name

        if value is None:
            continue
        out[
            capo_sagemaker.types.active_cluster_operation_name._deserialize_aws_json_1_1(
                key
            )
        ] = value
    return out
