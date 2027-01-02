"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EBSFilterName``."""

from typing import Literal, TypeAlias

EBSFilterName: TypeAlias = Literal["Finding",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EBSFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EBSFilterName) -> str:
    return value
