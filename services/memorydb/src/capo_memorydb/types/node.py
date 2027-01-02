"""Generated from Smithy shape ``com.amazonaws.memorydb#Node``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.endpoint
    import capo_memorydb.types.string
    import capo_memorydb.types.t_stamp


class Node(TypedDict, closed=True):
    name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The node identifier. A node name is a numeric identifier (0001, 0002, etc.). The combination of cluster name, shard name and node name uniquely identifies every node used in a customer's Amazon account.</p>"""
    status: NotRequired["capo_memorydb.types.string.String"]
    """<p>The status of the service update on the node</p>"""
    availability_zone: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Availability Zone in which the node resides</p>"""
    create_time: NotRequired["capo_memorydb.types.t_stamp.TStamp"]
    """<p>The date and time when the node was created.</p>"""
    endpoint: NotRequired["capo_memorydb.types.endpoint.Endpoint"]
    """<p>The hostname for connecting to this node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Node:
    out: Node = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("CreateTime") is not None:
        import capo_memorydb.types.t_stamp

        out["create_time"] = capo_memorydb.types.t_stamp._deserialize_aws_json_1_1(
            data["CreateTime"]
        )
    if data.get("Endpoint") is not None:
        import capo_memorydb.types.endpoint

        out["endpoint"] = capo_memorydb.types.endpoint._deserialize_aws_json_1_1(
            data["Endpoint"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Node:
    out: Node = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("CreateTime") is not None:
        import capo_memorydb.types.t_stamp

        out["create_time"] = capo_memorydb.types.t_stamp._deserialize_cbor(
            data["CreateTime"]
        )
    if data.get("Endpoint") is not None:
        import capo_memorydb.types.endpoint

        out["endpoint"] = capo_memorydb.types.endpoint._deserialize_cbor(
            data["Endpoint"]
        )
    return out
