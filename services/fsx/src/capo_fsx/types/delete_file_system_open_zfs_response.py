"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileSystemOpenZFSResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.backup_id
    import capo_fsx.types.tags


class DeleteFileSystemOpenZFSResponse(TypedDict, closed=True):
    final_backup_id: NotRequired["capo_fsx.types.backup_id.BackupId"]
    final_backup_tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFileSystemOpenZFSResponse:
    out: DeleteFileSystemOpenZFSResponse = {}  # type: ignore[typeddict-item]
    if data.get("FinalBackupId") is not None:
        out["final_backup_id"] = data["FinalBackupId"]
    if data.get("FinalBackupTags") is not None:
        import capo_fsx.types.tags

        out["final_backup_tags"] = capo_fsx.types.tags._deserialize_aws_json_1_1(
            data["FinalBackupTags"]
        )
    return out
