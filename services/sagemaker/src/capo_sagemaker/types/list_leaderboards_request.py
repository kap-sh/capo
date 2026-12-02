"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListLeaderboardsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_max_results
    import capo_sagemaker.types.next_token


class ListLeaderboardsRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_sagemaker.types.leaderboard_max_results.LeaderboardMaxResults"
    ]
    """<p>The maximum number of leaderboards to return in the response. The default is 20.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListLeaderboards</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of leaderboards, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListLeaderboardsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListLeaderboardsRequest:
    out: ListLeaderboardsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
