"""Generated from Smithy shape ``com.amazonaws.datazone#JobType``."""

from typing import Literal, TypeAlias, cast

JobType: TypeAlias = Literal["LINEAGE",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> JobType:
    return cast(JobType, data)
