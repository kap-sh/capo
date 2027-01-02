"""Generated from Smithy shape ``com.amazonaws.amplifygen3#FileReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.file_reference

FileReferenceList: TypeAlias = list[
    "capo_amplifygen3.types.file_reference.FileReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FileReferenceList:
    import capo_amplifygen3.types.file_reference

    out: FileReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.file_reference._deserialize_json(item))
    return out
