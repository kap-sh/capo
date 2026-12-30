"""Generated from Smithy shape ``com.amazonaws.connect#AttachedFileErrorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.attached_file_error

AttachedFileErrorsList: TypeAlias = list[
    "capo_connect.types.attached_file_error.AttachedFileError"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AttachedFileErrorsList:
    import capo_connect.types.attached_file_error

    out: AttachedFileErrorsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.attached_file_error.deserialize_json(item))
    return out
