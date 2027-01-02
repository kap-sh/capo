"""Generated from Smithy shape ``com.amazonaws.storagegateway#NFSFileShareInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.nfs_file_share_info

NFSFileShareInfoList: TypeAlias = list[
    "capo_storage_gateway.types.nfs_file_share_info.NFSFileShareInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NFSFileShareInfoList:
    import capo_storage_gateway.types.nfs_file_share_info

    out: NFSFileShareInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.nfs_file_share_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
