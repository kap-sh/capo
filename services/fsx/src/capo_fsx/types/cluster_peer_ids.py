"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeerIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_id

ClusterPeerIds: TypeAlias = list["capo_fsx.types.cluster_peer_id.ClusterPeerId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterPeerIds) -> list:
    return list(value)
