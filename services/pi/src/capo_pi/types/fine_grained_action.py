"""Generated from Smithy shape ``com.amazonaws.pi#FineGrainedAction``."""

from typing import Literal, TypeAlias

FineGrainedAction: TypeAlias = Literal[
    "DescribeDimensionKeys",
    "GetDimensionKeyDetails",
    "GetResourceMetrics",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FineGrainedAction) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FineGrainedAction) -> str:
    return value
