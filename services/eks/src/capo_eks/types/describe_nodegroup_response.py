"""Generated from Smithy shape ``com.amazonaws.eks#DescribeNodegroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.nodegroup


class DescribeNodegroupResponse(TypedDict, closed=True):
    nodegroup: NotRequired["capo_eks.types.nodegroup.Nodegroup"]
    """<p>The full description of your node group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeNodegroupResponse:
    out: DescribeNodegroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("nodegroup") is not None:
        import capo_eks.types.nodegroup

        out["nodegroup"] = capo_eks.types.nodegroup._deserialize_json(data["nodegroup"])
    return out
