"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodeLogicalIdsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.move_cluster_node_logical_ids_error

MoveClusterNodeLogicalIdsErrorList: TypeAlias = list[
    "capo_sagemaker.types.move_cluster_node_logical_ids_error.MoveClusterNodeLogicalIdsError"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodeLogicalIdsErrorList) -> list:
    import capo_sagemaker.types.move_cluster_node_logical_ids_error

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.move_cluster_node_logical_ids_error.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> MoveClusterNodeLogicalIdsErrorList:
    import capo_sagemaker.types.move_cluster_node_logical_ids_error

    out: MoveClusterNodeLogicalIdsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.move_cluster_node_logical_ids_error.deserialize_aws_json_1_1(
                item
            )
        )
    return out
