"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstanceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_id

InstanceIds: TypeAlias = list["capo_sagemaker.types.cluster_node_id.ClusterNodeId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> InstanceIds:
    return [item for item in data if item is not None]
