"""Generated from Smithy shape ``com.amazonaws.ssm#Node``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.node_capture_time
    import capo_ssm.types.node_id
    import capo_ssm.types.node_owner_info
    import capo_ssm.types.node_region
    import capo_ssm.types.node_type


class Node(TypedDict, closed=True):
    capture_time: NotRequired["capo_ssm.types.node_capture_time.NodeCaptureTime"]
    """<p>The UTC timestamp for when the managed node data was last captured.</p>"""
    id: NotRequired["capo_ssm.types.node_id.NodeId"]
    """<p>The ID of the managed node.</p>"""
    owner: NotRequired["capo_ssm.types.node_owner_info.NodeOwnerInfo"]
    """<p>Information about the ownership of the managed node.</p>"""
    region: NotRequired["capo_ssm.types.node_region.NodeRegion"]
    """<p>The Amazon Web Services Region that a managed node was created in or assigned to.</p>"""
    node_type: NotRequired["capo_ssm.types.node_type.NodeType"]
    """<p>Information about the type of node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Node:
    out: Node = {}  # type: ignore[typeddict-item]
    if data.get("CaptureTime") is not None:
        import capo_ssm.types.node_capture_time

        out["capture_time"] = (
            capo_ssm.types.node_capture_time._deserialize_aws_json_1_1(
                data["CaptureTime"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Owner") is not None:
        import capo_ssm.types.node_owner_info

        out["owner"] = capo_ssm.types.node_owner_info._deserialize_aws_json_1_1(
            data["Owner"]
        )
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("NodeType") is not None:
        import capo_ssm.types.node_type

        out["node_type"] = capo_ssm.types.node_type._deserialize_aws_json_1_1(
            data["NodeType"]
        )
    return out


def _redact_sensitive(value: Node) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "node_type" in value:
        import capo_ssm.types.node_type

        out["node_type"] = capo_ssm.types.node_type._redact_sensitive(
            value["node_type"]
        )
    return out
