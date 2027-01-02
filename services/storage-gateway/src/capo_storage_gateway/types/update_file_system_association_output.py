"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateFileSystemAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_arn


class UpdateFileSystemAssociationOutput(TypedDict, closed=True):
    file_system_association_arn: NotRequired[
        "capo_storage_gateway.types.file_system_association_arn.FileSystemAssociationARN"
    ]
    """<p>The ARN of the updated file system association.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateFileSystemAssociationOutput:
    out: UpdateFileSystemAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemAssociationARN") is not None:
        out["file_system_association_arn"] = data["FileSystemAssociationARN"]
    return out
