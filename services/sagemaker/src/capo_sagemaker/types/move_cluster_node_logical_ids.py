"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodeLogicalIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_logical_id

MoveClusterNodeLogicalIds: TypeAlias = list[
    "capo_sagemaker.types.cluster_node_logical_id.ClusterNodeLogicalId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MoveClusterNodeLogicalIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> MoveClusterNodeLogicalIds:
    return [item for item in data if item is not None]
