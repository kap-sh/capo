"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileSystemAssociationStatusDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_status_detail

FileSystemAssociationStatusDetails: TypeAlias = list[
    "capo_storage_gateway.types.file_system_association_status_detail.FileSystemAssociationStatusDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileSystemAssociationStatusDetails:
    import capo_storage_gateway.types.file_system_association_status_detail

    out: FileSystemAssociationStatusDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.file_system_association_status_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
