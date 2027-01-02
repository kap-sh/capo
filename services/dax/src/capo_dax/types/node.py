"""Generated from Smithy shape ``com.amazonaws.dax#Node``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.endpoint
    import capo_dax.types.string
    import capo_dax.types.t_stamp


class Node(TypedDict, closed=True):
    node_id: NotRequired["capo_dax.types.string.String"]
    """<p>A system-generated identifier for the node.</p>"""
    endpoint: NotRequired["capo_dax.types.endpoint.Endpoint"]
    """<p>The endpoint for the node, consisting of a DNS name and a port number. Client applications can connect directly to a node endpoint, if desired (as an alternative to allowing DAX client software to intelligently route requests and responses to nodes in the DAX cluster.</p>"""
    node_create_time: NotRequired["capo_dax.types.t_stamp.TStamp"]
    """<p>The date and time (in UNIX epoch format) when the node was launched.</p>"""
    availability_zone: NotRequired["capo_dax.types.string.String"]
    """<p>The Availability Zone (AZ) in which the node has been deployed.</p>"""
    node_status: NotRequired["capo_dax.types.string.String"]
    """<p>The current status of the node. For example: <code>available</code>.</p>"""
    parameter_group_status: NotRequired["capo_dax.types.string.String"]
    """<p>The status of the parameter group associated with this node. For example, <code>in-sync</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Node:
    out: Node = {}  # type: ignore[typeddict-item]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("Endpoint") is not None:
        import capo_dax.types.endpoint

        out["endpoint"] = capo_dax.types.endpoint._deserialize_aws_json_1_1(
            data["Endpoint"]
        )
    if data.get("NodeCreateTime") is not None:
        import capo_dax.types.t_stamp

        out["node_create_time"] = capo_dax.types.t_stamp._deserialize_aws_json_1_1(
            data["NodeCreateTime"]
        )
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("NodeStatus") is not None:
        out["node_status"] = data["NodeStatus"]
    if data.get("ParameterGroupStatus") is not None:
        out["parameter_group_status"] = data["ParameterGroupStatus"]
    return out
