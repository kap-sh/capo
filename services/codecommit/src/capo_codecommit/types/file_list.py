"""Generated from Smithy shape ``com.amazonaws.codecommit#FileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.file

FileList: TypeAlias = list["capo_codecommit.types.file.File"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileList:
    import capo_codecommit.types.file

    out: FileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.file._deserialize_aws_json_1_1(item))
    return out
