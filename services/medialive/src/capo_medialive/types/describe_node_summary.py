"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeNodeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_node_interface_mapping
    import capo_medialive.types.__string
    import capo_medialive.types.node_connection_state
    import capo_medialive.types.node_role
    import capo_medialive.types.node_state
    import capo_medialive.types.sdi_source_mappings


class DescribeNodeSummary(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the Node. It is automatically assigned when the Node is created."""
    channel_placement_groups: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """An array of IDs. Each ID is one ChannelPlacementGroup that is associated with this Node. Empty if the Node is not yet associated with any groups."""
    cluster_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the Cluster that the Node belongs to."""
    connection_state: NotRequired[
        "capo_medialive.types.node_connection_state.NodeConnectionState"
    ]
    """The current connection state of the Node."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID of the Node. Unique in the Cluster. The ID is the resource-id portion of the ARN."""
    instance_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The EC2 ARN of the Instance associated with the Node."""
    managed_instance_id: NotRequired["capo_medialive.types.__string.__string"]
    """At the routing layer will get it from the callerId/context for use with bring your own device."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The name that you specified for the Node."""
    node_interface_mappings: NotRequired[
        "capo_medialive.types.__list_of_node_interface_mapping.__listOfNodeInterfaceMapping"
    ]
    """Documentation update needed"""
    role: NotRequired["capo_medialive.types.node_role.NodeRole"]
    """The initial role current role of the Node in the Cluster. ACTIVE means the Node is available for encoding. BACKUP means the Node is a redundant Node and might get used if an ACTIVE Node fails."""
    state: NotRequired["capo_medialive.types.node_state.NodeState"]
    """The current state of the Node."""
    sdi_source_mappings: NotRequired[
        "capo_medialive.types.sdi_source_mappings.SdiSourceMappings"
    ]
    """An array of SDI source mappings. Each mapping connects one logical SdiSource to the physical SDI card and port that the physical SDI source uses."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeNodeSummary:
    out: DescribeNodeSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("channelPlacementGroups") is not None:
        import capo_medialive.types.__list_of__string

        out["channel_placement_groups"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["channelPlacementGroups"]
            )
        )
    if data.get("clusterId") is not None:
        out["cluster_id"] = data["clusterId"]
    if data.get("connectionState") is not None:
        import capo_medialive.types.node_connection_state

        out["connection_state"] = (
            capo_medialive.types.node_connection_state._deserialize_json(
                data["connectionState"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    if data.get("managedInstanceId") is not None:
        out["managed_instance_id"] = data["managedInstanceId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("nodeInterfaceMappings") is not None:
        import capo_medialive.types.__list_of_node_interface_mapping

        out["node_interface_mappings"] = (
            capo_medialive.types.__list_of_node_interface_mapping._deserialize_json(
                data["nodeInterfaceMappings"]
            )
        )
    if data.get("role") is not None:
        import capo_medialive.types.node_role

        out["role"] = capo_medialive.types.node_role._deserialize_json(data["role"])
    if data.get("state") is not None:
        import capo_medialive.types.node_state

        out["state"] = capo_medialive.types.node_state._deserialize_json(data["state"])
    if data.get("sdiSourceMappings") is not None:
        import capo_medialive.types.sdi_source_mappings

        out["sdi_source_mappings"] = (
            capo_medialive.types.sdi_source_mappings._deserialize_json(
                data["sdiSourceMappings"]
            )
        )
    return out
