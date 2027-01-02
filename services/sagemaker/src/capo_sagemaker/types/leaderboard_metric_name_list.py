"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardMetricNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_metric_name

LeaderboardMetricNameList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_metric_name.LeaderboardMetricName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardMetricNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> LeaderboardMetricNameList:
    return [item for item in data if item is not None]
