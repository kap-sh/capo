"""Generated from Smithy shape ``com.amazonaws.applicationinsights#Status``."""

from typing import Literal, TypeAlias, cast

Status: TypeAlias = Literal[
    "IGNORE",
    "RESOLVED",
    "PENDING",
    "RECURRING",
    "RECOVERING",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Status:
    return cast(Status, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> Status:
    return cast(Status, data)
