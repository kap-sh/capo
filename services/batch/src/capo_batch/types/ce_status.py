"""Generated from Smithy shape ``com.amazonaws.batch#CEStatus``."""

from typing import Literal, TypeAlias, cast

CEStatus: TypeAlias = Literal[
    "CREATING",
    "UPDATING",
    "DELETING",
    "DELETED",
    "VALID",
    "INVALID",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> CEStatus:
    return cast(CEStatus, data)
