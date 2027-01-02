"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_dimension_key
    import capo_sagemaker.types.leaderboard_candidate_dimension_value


class LeaderboardCandidateDimension(TypedDict, closed=True):
    key: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_dimension_key.LeaderboardCandidateDimensionKey"
    ]
    """<p>The dimension key.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_dimension_value.LeaderboardCandidateDimensionValue"
    ]
    """<p>The dimension value. The required format depends on the key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardCandidateDimension) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardCandidateDimension:
    out: LeaderboardCandidateDimension = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
