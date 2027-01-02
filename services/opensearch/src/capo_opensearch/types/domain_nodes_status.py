"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainNodesStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.availability_zone
    import capo_opensearch.types.node_id
    import capo_opensearch.types.node_status
    import capo_opensearch.types.node_type
    import capo_opensearch.types.open_search_partition_instance_type
    import capo_opensearch.types.storage_type_name
    import capo_opensearch.types.volume_size
    import capo_opensearch.types.volume_type


class DomainNodesStatus(TypedDict, closed=True):
    node_id: NotRequired["capo_opensearch.types.node_id.NodeId"]
    """<p>The ID of the node.</p>"""
    node_type: NotRequired["capo_opensearch.types.node_type.NodeType"]
    """<p>Indicates whether the nodes is a data, master, or UltraWarm node.</p>"""
    availability_zone: NotRequired[
        "capo_opensearch.types.availability_zone.AvailabilityZone"
    ]
    """<p>The Availability Zone of the node.</p>"""
    instance_type: NotRequired[
        "capo_opensearch.types.open_search_partition_instance_type.OpenSearchPartitionInstanceType"
    ]
    """<p>The instance type information of the node.</p>"""
    node_status: NotRequired["capo_opensearch.types.node_status.NodeStatus"]
    """<p>Indicates if the node is active or in standby.</p>"""
    storage_type: NotRequired["capo_opensearch.types.storage_type_name.StorageTypeName"]
    """<p>Indicates if the node has EBS or instance storage. </p>"""
    storage_volume_type: NotRequired["capo_opensearch.types.volume_type.VolumeType"]
    """<p>If the nodes has EBS storage, indicates if the volume type is gp2 or gp3. Only applicable for data nodes. </p>"""
    storage_size: NotRequired["capo_opensearch.types.volume_size.VolumeSize"]
    """<p>The storage size of the node, in GiB.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainNodesStatus:
    out: DomainNodesStatus = {}  # type: ignore[typeddict-item]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("NodeType") is not None:
        import capo_opensearch.types.node_type

        out["node_type"] = capo_opensearch.types.node_type._deserialize_json(
            data["NodeType"]
        )
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("InstanceType") is not None:
        import capo_opensearch.types.open_search_partition_instance_type

        out["instance_type"] = (
            capo_opensearch.types.open_search_partition_instance_type._deserialize_json(
                data["InstanceType"]
            )
        )
    if data.get("NodeStatus") is not None:
        import capo_opensearch.types.node_status

        out["node_status"] = capo_opensearch.types.node_status._deserialize_json(
            data["NodeStatus"]
        )
    if data.get("StorageType") is not None:
        out["storage_type"] = data["StorageType"]
    if data.get("StorageVolumeType") is not None:
        import capo_opensearch.types.volume_type

        out["storage_volume_type"] = (
            capo_opensearch.types.volume_type._deserialize_json(
                data["StorageVolumeType"]
            )
        )
    if data.get("StorageSize") is not None:
        out["storage_size"] = data["StorageSize"]
    return out
