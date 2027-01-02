"""Generated from Smithy shape ``com.amazonaws.deadline#RequiredFileSystemLocationNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.file_system_location_name

RequiredFileSystemLocationNames: TypeAlias = list[
    "capo_deadline.types.file_system_location_name.FileSystemLocationName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredFileSystemLocationNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> RequiredFileSystemLocationNames:
    return [item for item in data if item is not None]
