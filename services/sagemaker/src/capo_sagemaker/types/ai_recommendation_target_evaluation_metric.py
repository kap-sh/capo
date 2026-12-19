"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationTargetEvaluationMetric``."""

from typing import Literal, TypeAlias, cast

"""<p>The metric a <code>TargetEvaluation</code> reports: a numeric target's metric, or <code>concurrency</code>, which the service adds.</p>"""
AIRecommendationTargetEvaluationMetric: TypeAlias = Literal[
    "ttft-ms",
    "throughput",
    "cost",
    "request-latency-ms",
    "requests-per-second",
    "cost-per-million-tokens",
    "concurrency",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationTargetEvaluationMetric) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AIRecommendationTargetEvaluationMetric:
    return cast(AIRecommendationTargetEvaluationMetric, data)
