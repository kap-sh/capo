"""Generated from Smithy shape ``com.amazonaws.connect#AttachedFilesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.attached_file

AttachedFilesList: TypeAlias = list["capo_connect.types.attached_file.AttachedFile"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttachedFilesList:
    import capo_connect.types.attached_file

    out: AttachedFilesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.attached_file._deserialize_json(item))
    return out
