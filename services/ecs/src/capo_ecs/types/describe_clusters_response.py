"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeClustersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.clusters
    import capo_ecs.types.failures


class DescribeClustersResponse(TypedDict, closed=True):
    clusters: NotRequired["capo_ecs.types.clusters.Clusters"]
    """<p>The list of clusters.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeClustersResponse:
    out: DescribeClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusters") is not None:
        import capo_ecs.types.clusters

        out["clusters"] = capo_ecs.types.clusters._deserialize_aws_json_1_1(
            data["clusters"]
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out
