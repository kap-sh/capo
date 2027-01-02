"""Generated from Smithy shape ``com.amazonaws.clouddirectory#DirectoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.directory

DirectoryList: TypeAlias = list["capo_clouddirectory.types.directory.Directory"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DirectoryList:
    import capo_clouddirectory.types.directory

    out: DirectoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.directory._deserialize_json(item))
    return out
