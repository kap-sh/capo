"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ParticipantType``."""

from typing import Literal, TypeAlias

ParticipantType: TypeAlias = Literal[
    "SENDER",
    "RECEIVER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParticipantType) -> str:
    return value
