"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#ClientMode``."""

from typing import Literal, TypeAlias

ClientMode: TypeAlias = Literal[
    "SOURCE",
    "DESTINATION",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClientMode) -> str:
    return value
