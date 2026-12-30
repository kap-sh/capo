"""Generated from Smithy shape ``com.amazonaws.deadline#UpdateJobLifecycleStatus``."""

from typing import Literal, TypeAlias

UpdateJobLifecycleStatus: TypeAlias = Literal["ARCHIVED",]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateJobLifecycleStatus) -> str:
    return value
