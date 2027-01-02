"""Generated from Smithy shape ``com.amazonaws.eks#DescribeNodegroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DescribeNodegroupRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    nodegroup_name: "capo_eks.types.string.String"
    """<p>The name of the node group to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeNodegroupRequest) -> dict:
    out: dict = {}
    return out
