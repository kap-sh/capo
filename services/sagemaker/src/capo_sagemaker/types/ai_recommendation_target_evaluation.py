"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationTargetEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_measured_value
    import capo_sagemaker.types.ai_recommendation_stat
    import capo_sagemaker.types.ai_recommendation_target_evaluation_metric
    import capo_sagemaker.types.ai_recommendation_target_result
    import capo_sagemaker.types.ai_recommendation_target_value


class AIRecommendationTargetEvaluation(TypedDict, closed=True):
    metric: NotRequired[
        "capo_sagemaker.types.ai_recommendation_target_evaluation_metric.AIRecommendationTargetEvaluationMetric"
    ]
    """<p>The metric this result is for: a numeric target's, or <code>concurrency</code>.</p>"""
    stat: NotRequired[
        "capo_sagemaker.types.ai_recommendation_stat.AIRecommendationStat"
    ]
    """<p>Absent for metrics that take no statistic.</p>"""
    target: NotRequired[
        "capo_sagemaker.types.ai_recommendation_target_value.AIRecommendationTargetValue"
    ]
    """<p>The threshold, as requested; for the <code>concurrency</code> entry, the concurrency the workload requires.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.ai_recommendation_measured_value.AIRecommendationMeasuredValue"
    ]
    """<p>The measured value, rounded; for the <code>concurrency</code> entry, the concurrency the deployment carries. With a stated concurrency, rates and cost are those at that load, or at the deployment's full capacity when it carries less. <code>Result</code> is judged on the unrounded value.</p>"""
    result: NotRequired[
        "capo_sagemaker.types.ai_recommendation_target_result.AIRecommendationTargetResult"
    ]
    """<p> <code>MET</code> when the measured value is within <code>Target</code>: at or below it for a ceiling, and at or above it for a floor. Otherwise, <code>NOT_MET</code>. The result is judged on the unrounded value, so a <code>Value</code> that equals <code>Target</code> after rounding can be <code>NOT_MET</code>. For the <code>concurrency</code> entry, <code>Target</code> is the larger of the AIWorkloadConfig's <code>concurrency</code> and its <code>concurrency_min</code> floor, of those that apply, <code>Value</code> is the concurrency the deployment carries (<code>InstanceCount</code> times <code>CopyCountPerInstance</code> times the <code>ClientSideConcurrency</code> of each copy), and the result is <code>MET</code> when <code>Value</code> is at least <code>Target</code>. A recommendation meets the targets only when every result is <code>MET</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationTargetEvaluation) -> dict:
    out: dict = {}
    if "metric" in value:
        import capo_sagemaker.types.ai_recommendation_target_evaluation_metric

        out["Metric"] = (
            capo_sagemaker.types.ai_recommendation_target_evaluation_metric.serialize_aws_json_1_1(
                value["metric"]
            )
        )
    if "stat" in value:
        import capo_sagemaker.types.ai_recommendation_stat

        out["Stat"] = (
            capo_sagemaker.types.ai_recommendation_stat.serialize_aws_json_1_1(
                value["stat"]
            )
        )
    if "target" in value:
        out["Target"] = (
            "NaN"
            if value["target"] != value["target"]
            else "Infinity"
            if value["target"] == float("inf")
            else "-Infinity"
            if value["target"] == float("-inf")
            else value["target"]
        )
    if "value" in value:
        out["Value"] = (
            "NaN"
            if value["value"] != value["value"]
            else "Infinity"
            if value["value"] == float("inf")
            else "-Infinity"
            if value["value"] == float("-inf")
            else value["value"]
        )
    if "result" in value:
        import capo_sagemaker.types.ai_recommendation_target_result

        out["Result"] = (
            capo_sagemaker.types.ai_recommendation_target_result.serialize_aws_json_1_1(
                value["result"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendationTargetEvaluation:
    out: AIRecommendationTargetEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("Metric") is not None:
        import capo_sagemaker.types.ai_recommendation_target_evaluation_metric

        out["metric"] = (
            capo_sagemaker.types.ai_recommendation_target_evaluation_metric.deserialize_aws_json_1_1(
                data["Metric"]
            )
        )
    if data.get("Stat") is not None:
        import capo_sagemaker.types.ai_recommendation_stat

        out["stat"] = (
            capo_sagemaker.types.ai_recommendation_stat.deserialize_aws_json_1_1(
                data["Stat"]
            )
        )
    if data.get("Target") is not None:
        out["target"] = float(data["Target"])
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    if data.get("Result") is not None:
        import capo_sagemaker.types.ai_recommendation_target_result

        out["result"] = (
            capo_sagemaker.types.ai_recommendation_target_result.deserialize_aws_json_1_1(
                data["Result"]
            )
        )
    return out
