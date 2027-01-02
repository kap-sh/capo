"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardMetricMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_metric_name
    import capo_sagemaker.types.leaderboard_metric_value

LeaderboardMetricMap: TypeAlias = dict[
    "capo_sagemaker.types.leaderboard_metric_name.LeaderboardMetricName",
    "capo_sagemaker.types.leaderboard_metric_value.LeaderboardMetricValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LeaderboardMetricMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = (
            "NaN"
            if value != value
            else "Infinity"
            if value == float("inf")
            else "-Infinity"
            if value == float("-inf")
            else value
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardMetricMap:
    out: LeaderboardMetricMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
