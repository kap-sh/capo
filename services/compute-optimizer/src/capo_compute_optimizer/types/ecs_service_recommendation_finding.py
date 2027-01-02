"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendationFinding``."""

from typing import Literal, TypeAlias, cast

ECSServiceRecommendationFinding: TypeAlias = Literal[
    "Optimized",
    "Underprovisioned",
    "Overprovisioned",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ECSServiceRecommendationFinding:
    return cast(ECSServiceRecommendationFinding, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ECSServiceRecommendationFinding:
    return cast(ECSServiceRecommendationFinding, data)
