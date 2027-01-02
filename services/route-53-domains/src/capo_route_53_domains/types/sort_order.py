"""Generated from Smithy shape ``com.amazonaws.route53domains#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrder) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortOrder) -> str:
    return value
