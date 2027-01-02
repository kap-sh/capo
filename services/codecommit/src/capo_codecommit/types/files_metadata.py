"""Generated from Smithy shape ``com.amazonaws.codecommit#FilesMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.file_metadata

FilesMetadata: TypeAlias = list["capo_codecommit.types.file_metadata.FileMetadata"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FilesMetadata:
    import capo_codecommit.types.file_metadata

    out: FilesMetadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.file_metadata._deserialize_aws_json_1_1(item))
    return out
