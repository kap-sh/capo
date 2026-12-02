"""Generated from Smithy shape ``com.amazonaws.amplifygen3#FileReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.file_reference

FileReferenceList: TypeAlias = list[
    "capo_amplifygen3.types.file_reference.FileReference"
]


# --- restJson1 ser/de ---
def serialize_json(value: FileReferenceList) -> list:
    import capo_amplifygen3.types.file_reference

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.file_reference.serialize_json(item))
    return out


def deserialize_json(data: list) -> FileReferenceList:
    import capo_amplifygen3.types.file_reference

    out: FileReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.file_reference.deserialize_json(item))
    return out
