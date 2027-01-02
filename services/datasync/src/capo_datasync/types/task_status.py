"""Generated from Smithy shape ``com.amazonaws.datasync#TaskStatus``."""

from typing import Literal, TypeAlias, cast

TaskStatus: TypeAlias = Literal[
    "AVAILABLE",
    "CREATING",
    "QUEUED",
    "RUNNING",
    "UNAVAILABLE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> TaskStatus:
    return cast(TaskStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> TaskStatus:
    return cast(TaskStatus, data)
