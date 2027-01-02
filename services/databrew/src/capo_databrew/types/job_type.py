"""Generated from Smithy shape ``com.amazonaws.databrew#JobType``."""

from typing import Literal, TypeAlias, cast

JobType: TypeAlias = Literal[
    "PROFILE",
    "RECIPE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> JobType:
    return cast(JobType, data)
