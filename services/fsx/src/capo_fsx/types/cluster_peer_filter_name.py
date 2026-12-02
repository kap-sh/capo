"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerFilterName``."""

from typing import Literal, TypeAlias, cast

ClusterPeerFilterName: TypeAlias = Literal["file-system-id",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClusterPeerFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ClusterPeerFilterName:
    return cast(ClusterPeerFilterName, data)
