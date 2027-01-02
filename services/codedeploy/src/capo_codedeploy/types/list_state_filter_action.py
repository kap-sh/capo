"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListStateFilterAction``."""

from typing import Literal, TypeAlias

ListStateFilterAction: TypeAlias = Literal[
    "include",
    "exclude",
    "ignore",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListStateFilterAction) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListStateFilterAction) -> str:
    return value
