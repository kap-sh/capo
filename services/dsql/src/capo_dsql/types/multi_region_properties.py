"""Generated from Smithy shape ``com.amazonaws.dsql#MultiRegionProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_arn_list
    import capo_dsql.types.region


class MultiRegionProperties(TypedDict, closed=True):
    witness_region: NotRequired["capo_dsql.types.region.Region"]
    """<p>The Amazon Web Services Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum.</p>"""
    clusters: NotRequired["capo_dsql.types.cluster_arn_list.ClusterArnList"]
    """<p>The set of peered clusters that form the multi-Region cluster configuration. Each peered cluster represents a database instance in a different Amazon Web Services Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: MultiRegionProperties) -> dict:
    out: dict = {}
    if "witness_region" in value:
        out["witnessRegion"] = value["witness_region"]
    if "clusters" in value:
        import capo_dsql.types.cluster_arn_list

        out["clusters"] = capo_dsql.types.cluster_arn_list.serialize_json(
            value["clusters"]
        )
    return out


def deserialize_json(data: dict) -> MultiRegionProperties:
    out: MultiRegionProperties = {}  # type: ignore[typeddict-item]
    if data.get("witnessRegion") is not None:
        out["witness_region"] = data["witnessRegion"]
    if data.get("clusters") is not None:
        import capo_dsql.types.cluster_arn_list

        out["clusters"] = capo_dsql.types.cluster_arn_list.deserialize_json(
            data["clusters"]
        )
    return out
