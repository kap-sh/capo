"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileSystemAssociationStatusDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_sync_error_code


class FileSystemAssociationStatusDetail(TypedDict, closed=True):
    error_code: NotRequired[
        "capo_storage_gateway.types.file_system_association_sync_error_code.FileSystemAssociationSyncErrorCode"
    ]
    """<p>The error code for a given file system association status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileSystemAssociationStatusDetail:
    out: FileSystemAssociationStatusDetail = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    return out
