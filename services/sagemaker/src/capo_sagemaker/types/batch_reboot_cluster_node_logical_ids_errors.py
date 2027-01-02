"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchRebootClusterNodeLogicalIdsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_reboot_cluster_node_logical_ids_error

BatchRebootClusterNodeLogicalIdsErrors: TypeAlias = list[
    "capo_sagemaker.types.batch_reboot_cluster_node_logical_ids_error.BatchRebootClusterNodeLogicalIdsError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchRebootClusterNodeLogicalIdsErrors:
    import capo_sagemaker.types.batch_reboot_cluster_node_logical_ids_error

    out: BatchRebootClusterNodeLogicalIdsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.batch_reboot_cluster_node_logical_ids_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
