"""Generated from Smithy shape ``com.amazonaws.codedeploy#ApplicationRevisionSortBy``."""

from typing import Literal, TypeAlias

ApplicationRevisionSortBy: TypeAlias = Literal[
    "registerTime",
    "firstUsedTime",
    "lastUsedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationRevisionSortBy) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationRevisionSortBy) -> str:
    return value
