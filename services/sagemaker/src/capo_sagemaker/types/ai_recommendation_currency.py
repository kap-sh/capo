"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationCurrency``."""

from typing import Literal, TypeAlias, cast

"""<p>Currency of a cost figure.</p>"""
AIRecommendationCurrency: TypeAlias = Literal["USD",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationCurrency) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AIRecommendationCurrency:
    return cast(AIRecommendationCurrency, data)
