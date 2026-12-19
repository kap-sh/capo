"""Generated from Smithy shape ``com.amazonaws.dsql#PointInTimeSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_identifier
    import capo_dsql.types.point_in_time_target


class PointInTimeSource(TypedDict, closed=True):
    source_cluster_identifier: "capo_dsql.types.cluster_identifier.ClusterIdentifier"
    """<p>The source cluster's ID or ARN. You can specify the source cluster as either of the following:</p> <ul> <li> <p>The source cluster ID.</p> </li> <li> <p>The source cluster ARN.</p> </li> </ul> <p>The source cluster must be in the same partition, Amazon Web Services Region, and account as the new cluster. You can specify a deleted cluster until its <code>recoverableUntil</code> time.</p>"""
    target: "capo_dsql.types.point_in_time_target.PointInTimeTarget"
    """<p>The point in the source cluster's history to create the cluster from.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PointInTimeSource) -> dict:
    out: dict = {}
    out["sourceClusterIdentifier"] = value["source_cluster_identifier"]
    import capo_dsql.types.point_in_time_target

    out["target"] = capo_dsql.types.point_in_time_target.serialize_json(value["target"])
    return out


def deserialize_json(data: dict) -> PointInTimeSource:
    out: PointInTimeSource = {}  # type: ignore[typeddict-item]
    if data.get("sourceClusterIdentifier") is not None:
        out["source_cluster_identifier"] = data["sourceClusterIdentifier"]
    else:
        out["source_cluster_identifier"] = ""
    if data.get("target") is not None:
        import capo_dsql.types.point_in_time_target

        out["target"] = capo_dsql.types.point_in_time_target.deserialize_json(
            data["target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    return out
