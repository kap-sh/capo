"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSortMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_criterion_name
    import capo_sagemaker.types.leaderboard_metric_name


class LeaderboardSortMetric(TypedDict, closed=True):
    criterion_name: NotRequired[
        "capo_sagemaker.types.leaderboard_criterion_name.LeaderboardCriterionName"
    ]
    """<p>The name of the evaluation criterion that reports the metric.</p>"""
    metric_name: NotRequired[
        "capo_sagemaker.types.leaderboard_metric_name.LeaderboardMetricName"
    ]
    """<p>The name of the metric.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardSortMetric) -> dict:
    out: dict = {}
    if "criterion_name" in value:
        out["CriterionName"] = value["criterion_name"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    return out
