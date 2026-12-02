"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>Why a resource, or a change to it, failed.</p>"""
ErrorCode: TypeAlias = Literal[
    "VPC_NOT_FOUND",
    "EC2_SUBNET_NOT_FOUND",
    "EC2_SECURITY_GROUP_NOT_FOUND",
    "EC2_SUBNET_IP_EXHAUSTION",
    "IAM_ASSUME_ROLE_ACCESS_DENIED",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: ErrorCode) -> str:
    return value


def deserialize_json(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
