"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateDimensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_dimension

LeaderboardCandidateDimensionList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_candidate_dimension.LeaderboardCandidateDimension"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardCandidateDimensionList) -> list:
    import capo_sagemaker.types.leaderboard_candidate_dimension

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.leaderboard_candidate_dimension._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LeaderboardCandidateDimensionList:
    import capo_sagemaker.types.leaderboard_candidate_dimension

    out: LeaderboardCandidateDimensionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_candidate_dimension._deserialize_aws_json_1_1(
                item
            )
        )
    return out
