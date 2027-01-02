"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardRequiredMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_required_metric

LeaderboardRequiredMetricList: TypeAlias = list[
    "capo_sagemaker.types.leaderboard_required_metric.LeaderboardRequiredMetric"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardRequiredMetricList) -> list:
    import capo_sagemaker.types.leaderboard_required_metric

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.leaderboard_required_metric._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> LeaderboardRequiredMetricList:
    import capo_sagemaker.types.leaderboard_required_metric

    out: LeaderboardRequiredMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.leaderboard_required_metric._deserialize_aws_json_1_1(
                item
            )
        )
    return out
