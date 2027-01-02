"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationStat``."""

from typing import Literal, TypeAlias, cast

"""<p>A statistic over a level's requests. In a numeric performance target, <code>ttft-ms</code> and <code>request-latency-ms</code> take <code>p50</code> or <code>p90</code> (<code>p50</code> when omitted; <code>p99</code> is not supported yet), and the other metrics take no statistic.</p>"""
AIRecommendationStat: TypeAlias = Literal[
    "average",
    "p50",
    "p90",
    "p95",
    "p99",
    "max",
    "min",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationStat) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AIRecommendationStat:
    return cast(AIRecommendationStat, data)
