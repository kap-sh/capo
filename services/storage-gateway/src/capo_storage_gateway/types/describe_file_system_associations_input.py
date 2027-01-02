"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeFileSystemAssociationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_arn_list


class DescribeFileSystemAssociationsInput(TypedDict, closed=True):
    file_system_association_arn_list: "capo_storage_gateway.types.file_system_association_arn_list.FileSystemAssociationARNList"
    """<p>An array containing the Amazon Resource Name (ARN) of each file system association to be described.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFileSystemAssociationsInput) -> dict:
    out: dict = {}
    import capo_storage_gateway.types.file_system_association_arn_list

    out["FileSystemAssociationARNList"] = (
        capo_storage_gateway.types.file_system_association_arn_list._serialize_aws_json_1_1(
            value["file_system_association_arn_list"]
        )
    )
    return out
