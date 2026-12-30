"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#AcceptCodeValidation``."""

from typing import Literal, TypeAlias

AcceptCodeValidation: TypeAlias = Literal[
    "IGNORE",
    "ENFORCE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcceptCodeValidation) -> str:
    return value
