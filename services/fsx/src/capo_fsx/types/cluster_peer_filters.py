"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_filter

ClusterPeerFilters: TypeAlias = list[
    "capo_fsx.types.cluster_peer_filter.ClusterPeerFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterPeerFilters) -> list:
    import capo_fsx.types.cluster_peer_filter

    out: list = []
    for item in value:
        out.append(capo_fsx.types.cluster_peer_filter._serialize_aws_json_1_1(item))
    return out
