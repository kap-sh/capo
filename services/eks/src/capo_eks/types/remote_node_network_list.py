"""Generated from Smithy shape ``com.amazonaws.eks#RemoteNodeNetworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.remote_node_network

RemoteNodeNetworkList: TypeAlias = list[
    "capo_eks.types.remote_node_network.RemoteNodeNetwork"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteNodeNetworkList) -> list:
    import capo_eks.types.remote_node_network

    out: list = []
    for item in value:
        out.append(capo_eks.types.remote_node_network._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RemoteNodeNetworkList:
    import capo_eks.types.remote_node_network

    out: RemoteNodeNetworkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.remote_node_network._deserialize_json(item))
    return out
