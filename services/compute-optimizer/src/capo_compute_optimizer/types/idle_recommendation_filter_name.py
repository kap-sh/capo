"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleRecommendationFilterName``."""

from typing import Literal, TypeAlias

IdleRecommendationFilterName: TypeAlias = Literal[
    "Finding",
    "ResourceType",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: IdleRecommendationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: IdleRecommendationFilterName) -> str:
    return value
