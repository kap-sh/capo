"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer

ClusterPeers: TypeAlias = list["capo_fsx.types.cluster_peer.ClusterPeer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterPeers:
    import capo_fsx.types.cluster_peer

    out: ClusterPeers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.cluster_peer._deserialize_aws_json_1_1(item))
    return out
