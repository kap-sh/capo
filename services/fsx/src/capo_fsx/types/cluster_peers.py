"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer

ClusterPeers: TypeAlias = list["capo_fsx.types.cluster_peer.ClusterPeer"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClusterPeers) -> list:
    import capo_fsx.types.cluster_peer

    out: list = []
    for item in value:
        out.append(capo_fsx.types.cluster_peer.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> ClusterPeers:
    import capo_fsx.types.cluster_peer

    out: ClusterPeers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.cluster_peer.deserialize_aws_json_1_1(item))
    return out
