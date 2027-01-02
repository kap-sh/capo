"""Generated from Smithy shape ``com.amazonaws.storagegateway#SMBFileShareInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.smb_file_share_info

SMBFileShareInfoList: TypeAlias = list[
    "capo_storage_gateway.types.smb_file_share_info.SMBFileShareInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SMBFileShareInfoList:
    import capo_storage_gateway.types.smb_file_share_info

    out: SMBFileShareInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.smb_file_share_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
