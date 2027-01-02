"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBRecommendationFilterName``."""

from typing import Literal, TypeAlias

RDSDBRecommendationFilterName: TypeAlias = Literal[
    "InstanceFinding",
    "InstanceFindingReasonCode",
    "StorageFinding",
    "StorageFindingReasonCode",
    "Idle",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RDSDBRecommendationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RDSDBRecommendationFilterName) -> str:
    return value
