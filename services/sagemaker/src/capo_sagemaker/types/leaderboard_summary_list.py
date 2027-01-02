"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_summary

LeaderboardSummaryList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_summary.LeaderboardSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LeaderboardSummaryList:
    import capo_sagemaker.types.leaderboard_summary

    out: LeaderboardSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_summary._deserialize_aws_json_1_1(item)
        )
    return out
