"""Generated from Smithy shape ``com.amazonaws.efs#FileSystemDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.file_system_description

FileSystemDescriptions: TypeAlias = list[
    "capo_efs.types.file_system_description.FileSystemDescription"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FileSystemDescriptions:
    import capo_efs.types.file_system_description

    out: FileSystemDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.file_system_description.deserialize_json(item))
    return out
