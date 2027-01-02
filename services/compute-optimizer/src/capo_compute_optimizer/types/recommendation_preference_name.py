"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RecommendationPreferenceName``."""

from typing import Literal, TypeAlias

RecommendationPreferenceName: TypeAlias = Literal[
    "EnhancedInfrastructureMetrics",
    "InferredWorkloadTypes",
    "ExternalMetricsPreference",
    "LookBackPeriodPreference",
    "PreferredResources",
    "UtilizationPreferences",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RecommendationPreferenceName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecommendationPreferenceName) -> str:
    return value
