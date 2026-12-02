"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListLeaderboardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_summary_list
    import capo_sagemaker.types.next_token


class ListLeaderboardsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_sagemaker.types.leaderboard_summary_list.LeaderboardSummaryList"
    ]
    """<p>The leaderboards in your account in the current Region.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of leaderboards, use it in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListLeaderboardsResponse) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_sagemaker.types.leaderboard_summary_list

        out["Items"] = (
            capo_sagemaker.types.leaderboard_summary_list.serialize_aws_json_1_1(
                value["items"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListLeaderboardsResponse:
    out: ListLeaderboardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_sagemaker.types.leaderboard_summary_list

        out["items"] = (
            capo_sagemaker.types.leaderboard_summary_list.deserialize_aws_json_1_1(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
