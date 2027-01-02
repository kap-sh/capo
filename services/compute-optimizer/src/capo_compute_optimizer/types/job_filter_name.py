"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#JobFilterName``."""

from typing import Literal, TypeAlias

JobFilterName: TypeAlias = Literal[
    "ResourceType",
    "JobStatus",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: JobFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: JobFilterName) -> str:
    return value
