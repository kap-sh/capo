"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#BadGatewayReason``."""

from typing import Literal, TypeAlias, cast

"""The reasons no usable answer came back."""
BadGatewayReason: TypeAlias = Literal[
    "PROFILE_NOT_FOUND",
    "PROFILE_ACCESS_DENIED",
    "PROFILE_RETRIEVAL_THROTTLED",
    "PROFILE_RETRIEVAL_FAILED",
    "PROFILE_UNREADABLE",
    "EXTENSION_INVALID_RESPONSE",
    "EXTENSION_CRASHED",
    "EXTENSION_INITIALIZE_FAILED",
    "EXTENSION_UNREADABLE",
    "EXTENSION_LOAD_FAILED",
    "REMOTE_UNREACHABLE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BadGatewayReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> BadGatewayReason:
    return cast(BadGatewayReason, data)
