"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCandidatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_summary_list
    import capo_sagemaker.types.next_token


class ListCandidatesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_summary_list.LeaderboardCandidateSummaryList"
    ]
    """<p>The candidates on the leaderboard that match the request.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of candidates, use it in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCandidatesResponse:
    out: ListCandidatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_sagemaker.types.leaderboard_candidate_summary_list

        out["items"] = (
            capo_sagemaker.types.leaderboard_candidate_summary_list._deserialize_aws_json_1_1(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
