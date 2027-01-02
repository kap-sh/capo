"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListEdgePackagingJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_packaging_job_summaries
    import capo_sagemaker.types.next_token


class ListEdgePackagingJobsResponse(TypedDict, closed=True):
    edge_packaging_job_summaries: NotRequired[
        "capo_sagemaker.types.edge_packaging_job_summaries.EdgePackagingJobSummaries"
    ]
    """<p>Summaries of edge packaging jobs.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>Token to use when calling the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEdgePackagingJobsResponse:
    out: ListEdgePackagingJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EdgePackagingJobSummaries") is not None:
        import capo_sagemaker.types.edge_packaging_job_summaries

        out["edge_packaging_job_summaries"] = (
            capo_sagemaker.types.edge_packaging_job_summaries._deserialize_aws_json_1_1(
                data["EdgePackagingJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
