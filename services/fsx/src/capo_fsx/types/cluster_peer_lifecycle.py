"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerLifecycle``."""

from typing import Literal, TypeAlias, cast

ClusterPeerLifecycle: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ClusterPeerLifecycle:
    return cast(ClusterPeerLifecycle, data)
