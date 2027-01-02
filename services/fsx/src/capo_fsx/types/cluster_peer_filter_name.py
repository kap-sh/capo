"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerFilterName``."""

from typing import Literal, TypeAlias

ClusterPeerFilterName: TypeAlias = Literal["file-system-id",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterPeerFilterName) -> str:
    return value
