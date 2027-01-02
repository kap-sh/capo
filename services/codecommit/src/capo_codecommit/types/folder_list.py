"""Generated from Smithy shape ``com.amazonaws.codecommit#FolderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.folder

FolderList: TypeAlias = list["capo_codecommit.types.folder.Folder"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FolderList:
    import capo_codecommit.types.folder

    out: FolderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.folder._deserialize_aws_json_1_1(item))
    return out
