"""Generated from Smithy shape ``com.amazonaws.applicationinsights#RecommendationType``."""

from typing import Literal, TypeAlias

RecommendationType: TypeAlias = Literal[
    "INFRA_ONLY",
    "WORKLOAD_ONLY",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecommendationType) -> str:
    return value
