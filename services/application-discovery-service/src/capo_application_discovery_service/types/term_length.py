"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#TermLength``."""

from typing import Literal, TypeAlias

TermLength: TypeAlias = Literal[
    "ONE_YEAR",
    "THREE_YEAR",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TermLength) -> str:
    return value
