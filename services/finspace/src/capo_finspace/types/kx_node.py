"""Generated from Smithy shape ``com.amazonaws.finspace#KxNode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.availability_zone_id
    import capo_finspace.types.kx_cluster_node_id_string
    import capo_finspace.types.kx_node_status
    import capo_finspace.types.timestamp


class KxNode(TypedDict, closed=True):
    node_id: NotRequired[
        "capo_finspace.types.kx_cluster_node_id_string.KxClusterNodeIdString"
    ]
    """<p>A unique identifier for the node.</p>"""
    availability_zone_id: NotRequired[
        "capo_finspace.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The identifier of the availability zones where subnets for the environment are created.</p>"""
    launch_time: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The time when a particular node is started. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    status: NotRequired["capo_finspace.types.kx_node_status.KxNodeStatus"]
    """<p> Specifies the status of the cluster nodes. </p> <ul> <li> <p> <code>RUNNING</code> – The node is actively serving.</p> </li> <li> <p> <code>PROVISIONING</code> – The node is being prepared.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KxNode:
    out: KxNode = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
    if data.get("launchTime") is not None:
        import capo_finspace.types.timestamp

        out["launch_time"] = capo_finspace.types.timestamp._deserialize_json(
            data["launchTime"]
        )
    if data.get("status") is not None:
        import capo_finspace.types.kx_node_status

        out["status"] = capo_finspace.types.kx_node_status._deserialize_json(
            data["status"]
        )
    return out
