"""Generated from Smithy shape ``com.amazonaws.entityresolution#JobStatus``."""

from typing import Literal, TypeAlias, cast

JobStatus: TypeAlias = Literal[
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    "QUEUED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> JobStatus:
    return cast(JobStatus, data)
