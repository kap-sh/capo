"""Generated from Smithy shape ``com.amazonaws.securityhub#FilePathList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.file_paths

FilePathList: TypeAlias = list["capo_securityhub.types.file_paths.FilePaths"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilePathList) -> list:
    import capo_securityhub.types.file_paths

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.file_paths._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FilePathList:
    import capo_securityhub.types.file_paths

    out: FilePathList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.file_paths._deserialize_json(item))
    return out
