"""Generated from Smithy shape ``com.amazonaws.acmpca#ReplicaFailureReason``."""

from typing import Literal, TypeAlias, cast

ReplicaFailureReason: TypeAlias = Literal[
    "REQUEST_TIMED_OUT",
    "LIMIT_EXCEEDED",
    "INVALID_TAG",
    "CONFLICT",
    "REQUEST_IN_PROGRESS",
    "OTHER",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ReplicaFailureReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ReplicaFailureReason:
    return cast(ReplicaFailureReason, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ReplicaFailureReason) -> str:
    return value


def deserialize_cbor(data: str) -> ReplicaFailureReason:
    return cast(ReplicaFailureReason, data)
