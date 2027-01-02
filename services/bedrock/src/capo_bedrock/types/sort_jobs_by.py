"""Generated from Smithy shape ``com.amazonaws.bedrock#SortJobsBy``."""

from typing import Literal, TypeAlias

SortJobsBy: TypeAlias = Literal["CreationTime",]


# --- restJson1 ser/de ---
def _serialize_json(value: SortJobsBy) -> str:
    return value
