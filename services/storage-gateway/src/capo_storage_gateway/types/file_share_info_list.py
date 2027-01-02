"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileShareInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_share_info

FileShareInfoList: TypeAlias = list[
    "capo_storage_gateway.types.file_share_info.FileShareInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileShareInfoList:
    import capo_storage_gateway.types.file_share_info

    out: FileShareInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.file_share_info._deserialize_aws_json_1_1(item)
        )
    return out
