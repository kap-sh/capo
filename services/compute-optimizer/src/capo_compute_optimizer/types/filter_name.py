"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#FilterName``."""

from typing import Literal, TypeAlias

FilterName: TypeAlias = Literal[
    "Finding",
    "FindingReasonCodes",
    "RecommendationSourceType",
    "InferredWorkloadTypes",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FilterName) -> str:
    return value
