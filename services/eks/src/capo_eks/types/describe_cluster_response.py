"""Generated from Smithy shape ``com.amazonaws.eks#DescribeClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.cluster


class DescribeClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_eks.types.cluster.Cluster"]
    """<p>The full description of your specified cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeClusterResponse:
    out: DescribeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_eks.types.cluster

        out["cluster"] = capo_eks.types.cluster._deserialize_json(data["cluster"])
    return out
