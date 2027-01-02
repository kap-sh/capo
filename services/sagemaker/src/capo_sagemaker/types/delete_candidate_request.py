"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteCandidateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.leaderboard_candidate_id


class DeleteCandidateRequest(TypedDict, closed=True):
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the leaderboard that the candidate belongs to.</p>"""
    candidate_id: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_id.LeaderboardCandidateId"
    ]
    """<p>The ID of the candidate to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteCandidateRequest) -> dict:
    out: dict = {}
    if "leaderboard_arn" in value:
        out["LeaderboardArn"] = value["leaderboard_arn"]
    if "candidate_id" in value:
        out["CandidateId"] = value["candidate_id"]
    return out
