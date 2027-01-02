"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#DescribeClustersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.clusters
    import capo_cloudhsm_v2.types.next_token


class DescribeClustersResponse(TypedDict, closed=True):
    clusters: NotRequired["capo_cloudhsm_v2.types.clusters.Clusters"]
    """<p>A list of clusters.</p>"""
    next_token: NotRequired["capo_cloudhsm_v2.types.next_token.NextToken"]
    """<p>An opaque string that indicates that the response contains only a subset of clusters. Use this value in a subsequent <code>DescribeClusters</code> request to get more clusters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeClustersResponse:
    out: DescribeClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Clusters") is not None:
        import capo_cloudhsm_v2.types.clusters

        out["clusters"] = capo_cloudhsm_v2.types.clusters._deserialize_aws_json_1_1(
            data["Clusters"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeClustersResponse:
    out: DescribeClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Clusters") is not None:
        import capo_cloudhsm_v2.types.clusters

        out["clusters"] = capo_cloudhsm_v2.types.clusters._deserialize_cbor(
            data["Clusters"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
