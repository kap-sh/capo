"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#HandshakeStatus``."""

from typing import Literal, TypeAlias, cast

HandshakeStatus: TypeAlias = Literal[
    "PENDING",
    "ACCEPTED",
    "REJECTED",
    "CANCELED",
    "EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HandshakeStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> HandshakeStatus:
    return cast(HandshakeStatus, data)
