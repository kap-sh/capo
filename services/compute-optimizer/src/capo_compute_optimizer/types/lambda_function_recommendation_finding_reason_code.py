"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionRecommendationFindingReasonCode``."""

from typing import Literal, TypeAlias, cast

LambdaFunctionRecommendationFindingReasonCode: TypeAlias = Literal[
    "MemoryOverprovisioned",
    "MemoryUnderprovisioned",
    "InsufficientData",
    "Inconclusive",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: str,
) -> LambdaFunctionRecommendationFindingReasonCode:
    return cast(LambdaFunctionRecommendationFindingReasonCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> LambdaFunctionRecommendationFindingReasonCode:
    return cast(LambdaFunctionRecommendationFindingReasonCode, data)
