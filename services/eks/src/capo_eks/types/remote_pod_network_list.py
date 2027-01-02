"""Generated from Smithy shape ``com.amazonaws.eks#RemotePodNetworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.remote_pod_network

RemotePodNetworkList: TypeAlias = list[
    "capo_eks.types.remote_pod_network.RemotePodNetwork"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RemotePodNetworkList) -> list:
    import capo_eks.types.remote_pod_network

    out: list = []
    for item in value:
        out.append(capo_eks.types.remote_pod_network._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RemotePodNetworkList:
    import capo_eks.types.remote_pod_network

    out: RemotePodNetworkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.remote_pod_network._deserialize_json(item))
    return out
