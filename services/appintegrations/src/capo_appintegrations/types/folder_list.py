"""Generated from Smithy shape ``com.amazonaws.appintegrations#FolderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.non_blank_long_string

FolderList: TypeAlias = list[
    "capo_appintegrations.types.non_blank_long_string.NonBlankLongString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FolderList) -> list:
    return list(value)


def _deserialize_json(data: list) -> FolderList:
    return [item for item in data if item is not None]
