"""Generated from Smithy shape ``com.amazonaws.memorydb#UpdateStrategy``."""

from typing import Literal, TypeAlias

UpdateStrategy: TypeAlias = Literal[
    "coordinated",
    "uncoordinated",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateStrategy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateStrategy) -> str:
    return value
