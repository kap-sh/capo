"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_summary

LeaderboardSummaryList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_summary.LeaderboardSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LeaderboardSummaryList) -> list:
    import capo_sagemaker.types.leaderboard_summary

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.leaderboard_summary.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> LeaderboardSummaryList:
    import capo_sagemaker.types.leaderboard_summary

    out: LeaderboardSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_summary.deserialize_aws_json_1_1(item)
        )
    return out
