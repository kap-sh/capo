"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationTargetResult``."""

from typing import Literal, TypeAlias, cast

"""<p>Whether a target is met. An enum rather than a boolean so a later outcome can be added compatibly.</p>"""
AIRecommendationTargetResult: TypeAlias = Literal[
    "MET",
    "NOT_MET",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationTargetResult) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AIRecommendationTargetResult:
    return cast(AIRecommendationTargetResult, data)
