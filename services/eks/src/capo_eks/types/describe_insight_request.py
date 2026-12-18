"""Generated from Smithy shape ``com.amazonaws.eks#DescribeInsightRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DescribeInsightRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of the cluster to describe the insight for.</p>"""
    id: "capo_eks.types.string.String"
    """<p>The identity of the insight to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeInsightRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeInsightRequest:
    out: DescribeInsightRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
