"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EBSFinding``."""

from typing import Literal, TypeAlias, cast

EBSFinding: TypeAlias = Literal[
    "Optimized",
    "NotOptimized",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> EBSFinding:
    return cast(EBSFinding, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EBSFinding:
    return cast(EBSFinding, data)
