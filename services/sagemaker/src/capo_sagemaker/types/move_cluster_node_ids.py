"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodeIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_id

MoveClusterNodeIds: TypeAlias = list[
    "capo_sagemaker.types.cluster_node_id.ClusterNodeId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MoveClusterNodeIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> MoveClusterNodeIds:
    return [item for item in data if item is not None]
