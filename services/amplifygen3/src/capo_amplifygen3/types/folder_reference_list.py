"""Generated from Smithy shape ``com.amazonaws.amplifygen3#FolderReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.folder_reference

FolderReferenceList: TypeAlias = list[
    "capo_amplifygen3.types.folder_reference.FolderReference"
]


# --- restJson1 ser/de ---
def serialize_json(value: FolderReferenceList) -> list:
    import capo_amplifygen3.types.folder_reference

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.folder_reference.serialize_json(item))
    return out


def deserialize_json(data: list) -> FolderReferenceList:
    import capo_amplifygen3.types.folder_reference

    out: FolderReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.folder_reference.deserialize_json(item))
    return out
