"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateEvaluationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_evaluation_result

LeaderboardCandidateEvaluationResultList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_candidate_evaluation_result.LeaderboardCandidateEvaluationResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LeaderboardCandidateEvaluationResultList:
    import capo_sagemaker.types.leaderboard_candidate_evaluation_result

    out: LeaderboardCandidateEvaluationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_candidate_evaluation_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
