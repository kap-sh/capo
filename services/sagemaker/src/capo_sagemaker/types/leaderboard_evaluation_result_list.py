"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardEvaluationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_evaluation_result

LeaderboardEvaluationResultList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_evaluation_result.LeaderboardEvaluationResult"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardEvaluationResultList) -> list:
    import capo_sagemaker.types.leaderboard_evaluation_result

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.leaderboard_evaluation_result._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LeaderboardEvaluationResultList:
    import capo_sagemaker.types.leaderboard_evaluation_result

    out: LeaderboardEvaluationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_evaluation_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
