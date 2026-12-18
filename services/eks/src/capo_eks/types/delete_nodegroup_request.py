"""Generated from Smithy shape ``com.amazonaws.eks#DeleteNodegroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DeleteNodegroupRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    nodegroup_name: "capo_eks.types.string.String"
    """<p>The name of the node group to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNodegroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNodegroupRequest:
    out: DeleteNodegroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("nodegroupName") is not None:
        out["nodegroup_name"] = data["nodegroupName"]
    else:
        out["nodegroup_name"] = ""
    return out
