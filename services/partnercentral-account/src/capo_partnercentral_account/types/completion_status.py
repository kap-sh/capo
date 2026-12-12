"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CompletionStatus``."""

from typing import Literal, TypeAlias, cast

CompletionStatus: TypeAlias = Literal[
    "COMPLETED",
    "DID_NOT_MEET",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CompletionStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> CompletionStatus:
    return cast(CompletionStatus, data)
