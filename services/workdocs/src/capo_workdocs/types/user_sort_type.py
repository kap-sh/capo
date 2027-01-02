"""Generated from Smithy shape ``com.amazonaws.workdocs#UserSortType``."""

from typing import Literal, TypeAlias

UserSortType: TypeAlias = Literal[
    "USER_NAME",
    "FULL_NAME",
    "STORAGE_LIMIT",
    "USER_STATUS",
    "STORAGE_USED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserSortType) -> str:
    return value
