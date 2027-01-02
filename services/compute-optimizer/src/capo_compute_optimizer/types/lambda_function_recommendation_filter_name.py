"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionRecommendationFilterName``."""

from typing import Literal, TypeAlias

LambdaFunctionRecommendationFilterName: TypeAlias = Literal[
    "Finding",
    "FindingReasonCode",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LambdaFunctionRecommendationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LambdaFunctionRecommendationFilterName) -> str:
    return value
