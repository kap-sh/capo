"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeFileSystemAssociationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_info_list


class DescribeFileSystemAssociationsOutput(TypedDict, closed=True):
    file_system_association_info_list: NotRequired[
        "capo_storage_gateway.types.file_system_association_info_list.FileSystemAssociationInfoList"
    ]
    """<p>An array containing the <code>FileSystemAssociationInfo</code> data type of each file system association to be described. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFileSystemAssociationsOutput:
    out: DescribeFileSystemAssociationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemAssociationInfoList") is not None:
        import capo_storage_gateway.types.file_system_association_info_list

        out["file_system_association_info_list"] = (
            capo_storage_gateway.types.file_system_association_info_list._deserialize_aws_json_1_1(
                data["FileSystemAssociationInfoList"]
            )
        )
    return out
