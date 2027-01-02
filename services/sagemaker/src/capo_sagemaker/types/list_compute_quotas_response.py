"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListComputeQuotasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.compute_quota_summary_list
    import capo_sagemaker.types.next_token


class ListComputeQuotasResponse(TypedDict, closed=True):
    compute_quota_summaries: NotRequired[
        "capo_sagemaker.types.compute_quota_summary_list.ComputeQuotaSummaryList"
    ]
    """<p>Summaries of the compute allocation definitions.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListComputeQuotasResponse:
    out: ListComputeQuotasResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComputeQuotaSummaries") is not None:
        import capo_sagemaker.types.compute_quota_summary_list

        out["compute_quota_summaries"] = (
            capo_sagemaker.types.compute_quota_summary_list._deserialize_aws_json_1_1(
                data["ComputeQuotaSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
