"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ContactWindow``."""

from typing import Literal, TypeAlias, cast

"""<p>A part of the day when a contact prefers to be reached. Valid values are <code>MORNING</code>, <code>AFTERNOON</code>, and <code>EVENING</code>.</p>"""
ContactWindow: TypeAlias = Literal[
    "MORNING",
    "AFTERNOON",
    "EVENING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ContactWindow) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ContactWindow:
    return cast(ContactWindow, data)
