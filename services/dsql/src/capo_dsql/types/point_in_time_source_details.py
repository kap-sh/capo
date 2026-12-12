"""Generated from Smithy shape ``com.amazonaws.dsql#PointInTimeSourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_arn


class PointInTimeSourceDetails(TypedDict, closed=True):
    source_cluster_arn: "capo_dsql.types.cluster_arn.ClusterArn"
    """<p>The ARN of the source cluster.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PointInTimeSourceDetails) -> dict:
    out: dict = {}
    out["sourceClusterArn"] = value["source_cluster_arn"]
    return out


def deserialize_json(data: dict) -> PointInTimeSourceDetails:
    out: PointInTimeSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("sourceClusterArn") is not None:
        out["source_cluster_arn"] = data["sourceClusterArn"]
    else:
        out["source_cluster_arn"] = ""
    return out
