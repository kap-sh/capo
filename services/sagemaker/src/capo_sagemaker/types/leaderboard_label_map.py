"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardLabelMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_label_key
    import capo_sagemaker.types.leaderboard_label_value

LeaderboardLabelMap: TypeAlias = dict[
    "capo_sagemaker.types.leaderboard_label_key.LeaderboardLabelKey",
    "capo_sagemaker.types.leaderboard_label_value.LeaderboardLabelValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LeaderboardLabelMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardLabelMap:
    out: LeaderboardLabelMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
