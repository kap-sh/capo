"""Generated from Smithy shape ``com.amazonaws.codecommit#ConflictDetailLevelTypeEnum``."""

from typing import Literal, TypeAlias

ConflictDetailLevelTypeEnum: TypeAlias = Literal[
    "FILE_LEVEL",
    "LINE_LEVEL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConflictDetailLevelTypeEnum) -> str:
    return value
