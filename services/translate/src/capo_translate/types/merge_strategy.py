"""Generated from Smithy shape ``com.amazonaws.translate#MergeStrategy``."""

from typing import Literal, TypeAlias

MergeStrategy: TypeAlias = Literal["OVERWRITE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MergeStrategy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MergeStrategy) -> str:
    return value
