"""Generated from Smithy shape ``com.amazonaws.kendra#FolderIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.folder_id

FolderIdList: TypeAlias = list["capo_kendra.types.folder_id.FolderId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FolderIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> FolderIdList:
    return [item for item in data if item is not None]
