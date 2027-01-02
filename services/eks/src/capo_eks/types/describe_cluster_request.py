"""Generated from Smithy shape ``com.amazonaws.eks#DescribeClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DescribeClusterRequest(TypedDict, closed=True):
    name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeClusterRequest) -> dict:
    out: dict = {}
    return out
