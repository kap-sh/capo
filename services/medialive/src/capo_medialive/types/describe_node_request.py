"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeNodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeNodeRequest(TypedDict, closed=True):
    cluster_id: "capo_medialive.types.__string.__string"
    """The ID of the cluster"""
    node_id: "capo_medialive.types.__string.__string"
    """The ID of the node."""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeNodeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeNodeRequest:
    out: DescribeNodeRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    else:
        out["cluster_id"] = ""
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    else:
        out["node_id"] = ""
    return out
