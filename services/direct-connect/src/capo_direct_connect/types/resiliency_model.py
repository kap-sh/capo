"""Generated from Smithy shape ``com.amazonaws.directconnect#ResiliencyModel``."""

from typing import Literal, TypeAlias

ResiliencyModel: TypeAlias = Literal[
    "maximum-resiliency",
    "high-resiliency",
    "basic-resiliency",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResiliencyModel) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResiliencyModel) -> str:
    return value
