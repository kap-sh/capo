"""Generated from Smithy shape ``com.amazonaws.entityresolution#JobType``."""

from typing import Literal, TypeAlias, cast

JobType: TypeAlias = Literal[
    "BATCH",
    "INCREMENTAL",
    "DELETE_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobType) -> str:
    return value


def _deserialize_json(data: str) -> JobType:
    return cast(JobType, data)
