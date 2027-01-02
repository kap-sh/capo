"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#DescribeRecommendationExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.next_token
    import capo_compute_optimizer.types.recommendation_export_jobs


class DescribeRecommendationExportJobsResponse(TypedDict, closed=True):
    recommendation_export_jobs: NotRequired[
        "capo_compute_optimizer.types.recommendation_export_jobs.RecommendationExportJobs"
    ]
    """<p>An array of objects that describe recommendation export jobs.</p>"""
    next_token: NotRequired["capo_compute_optimizer.types.next_token.NextToken"]
    """<p>The token to use to advance to the next page of export jobs.</p> <p>This value is null when there are no more pages of export jobs to return.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeRecommendationExportJobsResponse:
    out: DescribeRecommendationExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendationExportJobs") is not None:
        import capo_compute_optimizer.types.recommendation_export_jobs

        out["recommendation_export_jobs"] = (
            capo_compute_optimizer.types.recommendation_export_jobs._deserialize_aws_json_1_0(
                data["recommendationExportJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeRecommendationExportJobsResponse:
    out: DescribeRecommendationExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendationExportJobs") is not None:
        import capo_compute_optimizer.types.recommendation_export_jobs

        out["recommendation_export_jobs"] = (
            capo_compute_optimizer.types.recommendation_export_jobs._deserialize_cbor(
                data["recommendationExportJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
