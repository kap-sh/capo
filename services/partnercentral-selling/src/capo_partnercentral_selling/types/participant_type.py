"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ParticipantType``."""

from typing import Literal, TypeAlias, cast

"""<p>The role of the caller in an engagement invitation. Valid values are <code>SENDER</code> and <code>RECEIVER</code>.</p>"""
ParticipantType: TypeAlias = Literal[
    "SENDER",
    "RECEIVER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParticipantType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ParticipantType:
    return cast(ParticipantType, data)
