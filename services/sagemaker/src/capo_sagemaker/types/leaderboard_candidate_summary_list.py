"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_summary

LeaderboardCandidateSummaryList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_candidate_summary.LeaderboardCandidateSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LeaderboardCandidateSummaryList:
    import capo_sagemaker.types.leaderboard_candidate_summary

    out: LeaderboardCandidateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_candidate_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
