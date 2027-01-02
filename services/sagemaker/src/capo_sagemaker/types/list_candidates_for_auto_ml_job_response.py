"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCandidatesForAutoMLJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_candidates
    import capo_sagemaker.types.next_token


class ListCandidatesForAutoMLJobResponse(TypedDict, closed=True):
    candidates: NotRequired["capo_sagemaker.types.auto_ml_candidates.AutoMLCandidates"]
    """<p>Summaries about the <code>AutoMLCandidates</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCandidatesForAutoMLJobResponse:
    out: ListCandidatesForAutoMLJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Candidates") is not None:
        import capo_sagemaker.types.auto_ml_candidates

        out["candidates"] = (
            capo_sagemaker.types.auto_ml_candidates._deserialize_aws_json_1_1(
                data["Candidates"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
