"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LicenseRecommendationFilterName``."""

from typing import Literal, TypeAlias

LicenseRecommendationFilterName: TypeAlias = Literal[
    "Finding",
    "FindingReasonCode",
    "LicenseName",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LicenseRecommendationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LicenseRecommendationFilterName) -> str:
    return value
