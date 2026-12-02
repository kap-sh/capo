"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodesErrorCode``."""

from typing import Literal, TypeAlias, cast

MoveClusterNodesErrorCode: TypeAlias = Literal[
    "NodeIdNotFound",
    "InvalidNodeStatus",
    "NodeIdInUse",
    "NodeInstanceTypeMismatch",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodesErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> MoveClusterNodesErrorCode:
    return cast(MoveClusterNodesErrorCode, data)
