"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.cluster_network_settings
    import capo_medialive.types.cluster_state
    import capo_medialive.types.cluster_type


class UpdateClusterResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the Cluster."""
    channel_ids: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """An array of the IDs of the Channels that are associated with this Cluster. One Channel is associated with the Cluster as follows: A Channel belongs to a ChannelPlacementGroup. A ChannelPlacementGroup is attached to a Node. A Node belongs to a Cluster."""
    cluster_type: NotRequired["capo_medialive.types.cluster_type.ClusterType"]
    """The hardware type for the Cluster"""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID of the Cluster."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The user-specified name of the Cluster."""
    network_settings: NotRequired[
        "capo_medialive.types.cluster_network_settings.ClusterNetworkSettings"
    ]
    """Network settings that connect the Nodes in the Cluster to one or more of the Networks that the Cluster is associated with."""
    state: NotRequired["capo_medialive.types.cluster_state.ClusterState"]
    """The current state of the Cluster."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateClusterResponse:
    out: UpdateClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("channelIds") is not None:
        import capo_medialive.types.__list_of__string

        out["channel_ids"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["channelIds"]
        )
    if data.get("clusterType") is not None:
        import capo_medialive.types.cluster_type

        out["cluster_type"] = capo_medialive.types.cluster_type._deserialize_json(
            data["clusterType"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("networkSettings") is not None:
        import capo_medialive.types.cluster_network_settings

        out["network_settings"] = (
            capo_medialive.types.cluster_network_settings._deserialize_json(
                data["networkSettings"]
            )
        )
    if data.get("state") is not None:
        import capo_medialive.types.cluster_state

        out["state"] = capo_medialive.types.cluster_state._deserialize_json(
            data["state"]
        )
    return out
