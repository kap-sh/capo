"""Generated from Smithy shape ``com.amazonaws.codecommit#ConflictResolutionStrategyTypeEnum``."""

from typing import Literal, TypeAlias

ConflictResolutionStrategyTypeEnum: TypeAlias = Literal[
    "NONE",
    "ACCEPT_SOURCE",
    "ACCEPT_DESTINATION",
    "AUTOMERGE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConflictResolutionStrategyTypeEnum) -> str:
    return value
