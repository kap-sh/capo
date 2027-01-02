"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardRequiredMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_criterion_name
    import capo_sagemaker.types.leaderboard_metric_name_list


class LeaderboardRequiredMetric(TypedDict, closed=True):
    criterion_name: NotRequired[
        "capo_sagemaker.types.leaderboard_criterion_name.LeaderboardCriterionName"
    ]
    """<p>The name of the evaluation criterion.</p>"""
    metric_names: NotRequired[
        "capo_sagemaker.types.leaderboard_metric_name_list.LeaderboardMetricNameList"
    ]
    """<p>The names of the metrics for the criterion.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardRequiredMetric) -> dict:
    out: dict = {}
    if "criterion_name" in value:
        out["CriterionName"] = value["criterion_name"]
    if "metric_names" in value:
        import capo_sagemaker.types.leaderboard_metric_name_list

        out["MetricNames"] = (
            capo_sagemaker.types.leaderboard_metric_name_list._serialize_aws_json_1_1(
                value["metric_names"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardRequiredMetric:
    out: LeaderboardRequiredMetric = {}  # type: ignore[typeddict-item]
    if data.get("CriterionName") is not None:
        out["criterion_name"] = data["CriterionName"]
    if data.get("MetricNames") is not None:
        import capo_sagemaker.types.leaderboard_metric_name_list

        out["metric_names"] = (
            capo_sagemaker.types.leaderboard_metric_name_list._deserialize_aws_json_1_1(
                data["MetricNames"]
            )
        )
    return out
