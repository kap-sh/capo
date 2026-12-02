"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_filter_value

ClusterPeerFilterValues: TypeAlias = list[
    "capo_fsx.types.cluster_peer_filter_value.ClusterPeerFilterValue"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClusterPeerFilterValues) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> ClusterPeerFilterValues:
    return [item for item in data if item is not None]
