"""Generated from Smithy shape ``com.amazonaws.workdocs#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "FOLDER",
    "DOCUMENT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceType:
    return cast(ResourceType, data)
