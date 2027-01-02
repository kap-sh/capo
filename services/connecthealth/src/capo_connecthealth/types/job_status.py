"""Generated from Smithy shape ``com.amazonaws.connecthealth#JobStatus``."""

from typing import Literal, TypeAlias, cast

JobStatus: TypeAlias = Literal[
    "SUBMITTED",
    "IN_PROGRESS",
    "FAILED",
    "SUCCEEDED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> JobStatus:
    return cast(JobStatus, data)
