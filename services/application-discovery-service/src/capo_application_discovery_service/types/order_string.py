"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#orderString``."""

from typing import Literal, TypeAlias

orderString: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: orderString) -> str:
    return value
