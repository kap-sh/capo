"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileSystemAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_summary

FileSystemAssociationSummaryList: TypeAlias = list[
    "capo_storage_gateway.types.file_system_association_summary.FileSystemAssociationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FileSystemAssociationSummaryList:
    import capo_storage_gateway.types.file_system_association_summary

    out: FileSystemAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.file_system_association_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
