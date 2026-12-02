"""Generated from Smithy shape ``com.amazonaws.sagemaker#AddCandidateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_id


class AddCandidateResponse(TypedDict, closed=True):
    candidate_id: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_id.LeaderboardCandidateId"
    ]
    """<p>The ID of the candidate. If the candidate already existed, this is its existing ID.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AddCandidateResponse) -> dict:
    out: dict = {}
    if "candidate_id" in value:
        out["CandidateId"] = value["candidate_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AddCandidateResponse:
    out: AddCandidateResponse = {}  # type: ignore[typeddict-item]
    if data.get("CandidateId") is not None:
        out["candidate_id"] = data["CandidateId"]
    return out
