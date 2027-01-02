"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchRebootClusterNodesErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_reboot_cluster_nodes_error

BatchRebootClusterNodesErrors: TypeAlias = list[
    "capo_sagemaker.types.batch_reboot_cluster_nodes_error.BatchRebootClusterNodesError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchRebootClusterNodesErrors:
    import capo_sagemaker.types.batch_reboot_cluster_nodes_error

    out: BatchRebootClusterNodesErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.batch_reboot_cluster_nodes_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
