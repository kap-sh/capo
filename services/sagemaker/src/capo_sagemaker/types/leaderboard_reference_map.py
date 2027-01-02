"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardReferenceMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_reference_key
    import capo_sagemaker.types.leaderboard_reference_value

LeaderboardReferenceMap: TypeAlias = dict[
    "capo_sagemaker.types.leaderboard_reference_key.LeaderboardReferenceKey",
    "capo_sagemaker.types.leaderboard_reference_value.LeaderboardReferenceValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LeaderboardReferenceMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardReferenceMap:
    out: LeaderboardReferenceMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
