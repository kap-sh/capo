"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationRoutingStrategy``."""

from typing import Literal, TypeAlias, cast

"""<p>How an endpoint routes requests across its model copies; values from SageMaker AI's <code>RoutingStrategy</code>.</p>"""
AIRecommendationRoutingStrategy: TypeAlias = Literal[
    "LEAST_OUTSTANDING_REQUESTS",
    "RANDOM",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationRoutingStrategy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AIRecommendationRoutingStrategy:
    return cast(AIRecommendationRoutingStrategy, data)
