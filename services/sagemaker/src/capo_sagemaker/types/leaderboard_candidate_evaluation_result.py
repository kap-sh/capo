"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateEvaluationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_criterion_name
    import capo_sagemaker.types.leaderboard_metric_map
    import capo_sagemaker.types.leaderboard_source_id
    import capo_sagemaker.types.timestamp


class LeaderboardCandidateEvaluationResult(TypedDict, closed=True):
    criterion_name: NotRequired[
        "capo_sagemaker.types.leaderboard_criterion_name.LeaderboardCriterionName"
    ]
    """<p>The name of the evaluation criterion.</p>"""
    metrics: NotRequired[
        "capo_sagemaker.types.leaderboard_metric_map.LeaderboardMetricMap"
    ]
    """<p>The metric values for the criterion, as a map of metric name to value.</p>"""
    source_id: NotRequired[
        "capo_sagemaker.types.leaderboard_source_id.LeaderboardSourceId"
    ]
    """<p>The identifier of the source run that produced the result, such as an MLflow run ID.</p>"""
    recorded_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the evaluation result was produced.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LeaderboardCandidateEvaluationResult:
    out: LeaderboardCandidateEvaluationResult = {}  # type: ignore[typeddict-item]
    if data.get("CriterionName") is not None:
        out["criterion_name"] = data["CriterionName"]
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.leaderboard_metric_map

        out["metrics"] = (
            capo_sagemaker.types.leaderboard_metric_map._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    if data.get("RecordedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["recorded_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["RecordedAt"]
        )
    return out
