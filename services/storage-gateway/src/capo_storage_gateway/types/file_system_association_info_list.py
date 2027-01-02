"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileSystemAssociationInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_info

FileSystemAssociationInfoList: TypeAlias = list[
    "capo_storage_gateway.types.file_system_association_info.FileSystemAssociationInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileSystemAssociationInfoList:
    import capo_storage_gateway.types.file_system_association_info

    out: FileSystemAssociationInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.file_system_association_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
