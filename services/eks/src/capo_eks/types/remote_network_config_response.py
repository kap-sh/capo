"""Generated from Smithy shape ``com.amazonaws.eks#RemoteNetworkConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.remote_node_network_list
    import capo_eks.types.remote_pod_network_list


class RemoteNetworkConfigResponse(TypedDict, closed=True):
    remote_node_networks: NotRequired[
        "capo_eks.types.remote_node_network_list.RemoteNodeNetworkList"
    ]
    """<p>The list of network CIDRs that can contain hybrid nodes.</p>"""
    remote_pod_networks: NotRequired[
        "capo_eks.types.remote_pod_network_list.RemotePodNetworkList"
    ]
    """<p>The list of network CIDRs that can contain pods that run Kubernetes webhooks on hybrid nodes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoteNetworkConfigResponse:
    out: RemoteNetworkConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("remoteNodeNetworks") is not None:
        import capo_eks.types.remote_node_network_list

        out["remote_node_networks"] = (
            capo_eks.types.remote_node_network_list._deserialize_json(
                data["remoteNodeNetworks"]
            )
        )
    if data.get("remotePodNetworks") is not None:
        import capo_eks.types.remote_pod_network_list

        out["remote_pod_networks"] = (
            capo_eks.types.remote_pod_network_list._deserialize_json(
                data["remotePodNetworks"]
            )
        )
    return out
