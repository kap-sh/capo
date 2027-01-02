"""Generated from Smithy shape ``com.amazonaws.configservice#ChronologicalOrder``."""

from typing import Literal, TypeAlias

ChronologicalOrder: TypeAlias = Literal[
    "Reverse",
    "Forward",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChronologicalOrder) -> str:
    return value
