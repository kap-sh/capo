"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendationFilterName``."""

from typing import Literal, TypeAlias

ECSServiceRecommendationFilterName: TypeAlias = Literal[
    "Finding",
    "FindingReasonCode",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ECSServiceRecommendationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ECSServiceRecommendationFilterName) -> str:
    return value
