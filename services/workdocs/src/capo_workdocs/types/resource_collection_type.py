"""Generated from Smithy shape ``com.amazonaws.workdocs#ResourceCollectionType``."""

from typing import Literal, TypeAlias

ResourceCollectionType: TypeAlias = Literal["SHARED_WITH_ME",]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceCollectionType) -> str:
    return value
