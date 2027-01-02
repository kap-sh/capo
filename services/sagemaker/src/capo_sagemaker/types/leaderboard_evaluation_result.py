"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardEvaluationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_producer
    import capo_sagemaker.types.leaderboard_criterion_name
    import capo_sagemaker.types.leaderboard_metric_map
    import capo_sagemaker.types.leaderboard_reference_map
    import capo_sagemaker.types.leaderboard_source_id
    import capo_sagemaker.types.leaderboard_source_url
    import capo_sagemaker.types.timestamp


class LeaderboardEvaluationResult(TypedDict, closed=True):
    criterion_name: NotRequired[
        "capo_sagemaker.types.leaderboard_criterion_name.LeaderboardCriterionName"
    ]
    """<p>The name of the evaluation criterion.</p>"""
    metrics: NotRequired[
        "capo_sagemaker.types.leaderboard_metric_map.LeaderboardMetricMap"
    ]
    """<p>The metric values for the criterion, as a map of metric name to value.</p>"""
    producer: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_producer.LeaderboardCandidateProducer"
    ]
    """<p>The source that produced the evaluation result.</p>"""
    source_id: NotRequired[
        "capo_sagemaker.types.leaderboard_source_id.LeaderboardSourceId"
    ]
    """<p>The ID that the producer's system, such as MLflow, assigns to the evaluation run that produced the result. The ID must begin with a letter or number and can contain only letters, numbers, hyphens (-), and underscores (_).</p>"""
    source_url: NotRequired[
        "capo_sagemaker.types.leaderboard_source_url.LeaderboardSourceUrl"
    ]
    """<p>A URL where you can view the evaluation run that produced the result. The URL must begin with <code>https://</code>.</p>"""
    references: NotRequired[
        "capo_sagemaker.types.leaderboard_reference_map.LeaderboardReferenceMap"
    ]
    """<p>Key-value pairs that link the result to related resources. Keys can contain only Unicode letters, numbers, spaces, and the following characters: <code>_ . : / = + - @</code>. Values can't contain control characters or format characters.</p>"""
    recorded_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the evaluation result was produced. <code>ListCandidates</code> uses this value to find the candidate's most recent evaluation run.</p>"""
    ingested_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When SageMaker added the result to the leaderboard. SageMaker sets this value. If you specify it in <code>AddCandidate</code>, SageMaker ignores it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardEvaluationResult) -> dict:
    out: dict = {}
    if "criterion_name" in value:
        out["CriterionName"] = value["criterion_name"]
    if "metrics" in value:
        import capo_sagemaker.types.leaderboard_metric_map

        out["Metrics"] = (
            capo_sagemaker.types.leaderboard_metric_map._serialize_aws_json_1_1(
                value["metrics"]
            )
        )
    if "producer" in value:
        import capo_sagemaker.types.leaderboard_candidate_producer

        out["Producer"] = (
            capo_sagemaker.types.leaderboard_candidate_producer._serialize_aws_json_1_1(
                value["producer"]
            )
        )
    if "source_id" in value:
        out["SourceId"] = value["source_id"]
    if "source_url" in value:
        out["SourceUrl"] = value["source_url"]
    if "references" in value:
        import capo_sagemaker.types.leaderboard_reference_map

        out["References"] = (
            capo_sagemaker.types.leaderboard_reference_map._serialize_aws_json_1_1(
                value["references"]
            )
        )
    if "recorded_at" in value:
        import capo_sagemaker.types.timestamp

        out["RecordedAt"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["recorded_at"]
        )
    if "ingested_at" in value:
        import capo_sagemaker.types.timestamp

        out["IngestedAt"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["ingested_at"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardEvaluationResult:
    out: LeaderboardEvaluationResult = {}  # type: ignore[typeddict-item]
    if data.get("CriterionName") is not None:
        out["criterion_name"] = data["CriterionName"]
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.leaderboard_metric_map

        out["metrics"] = (
            capo_sagemaker.types.leaderboard_metric_map._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("Producer") is not None:
        import capo_sagemaker.types.leaderboard_candidate_producer

        out["producer"] = (
            capo_sagemaker.types.leaderboard_candidate_producer._deserialize_aws_json_1_1(
                data["Producer"]
            )
        )
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    if data.get("SourceUrl") is not None:
        out["source_url"] = data["SourceUrl"]
    if data.get("References") is not None:
        import capo_sagemaker.types.leaderboard_reference_map

        out["references"] = (
            capo_sagemaker.types.leaderboard_reference_map._deserialize_aws_json_1_1(
                data["References"]
            )
        )
    if data.get("RecordedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["recorded_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["RecordedAt"]
        )
    if data.get("IngestedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["ingested_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["IngestedAt"]
        )
    return out
