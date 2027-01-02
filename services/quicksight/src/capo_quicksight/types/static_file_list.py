"""Generated from Smithy shape ``com.amazonaws.quicksight#StaticFileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.static_file

StaticFileList: TypeAlias = list["capo_quicksight.types.static_file.StaticFile"]


# --- restJson1 ser/de ---
def _serialize_json(value: StaticFileList) -> list:
    import capo_quicksight.types.static_file

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.static_file._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StaticFileList:
    import capo_quicksight.types.static_file

    out: StaticFileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.static_file._deserialize_json(item))
    return out
