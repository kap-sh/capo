"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileSystemWindowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.backup_id
    import capo_fsx.types.tags


class DeleteFileSystemWindowsResponse(TypedDict, closed=True):
    final_backup_id: NotRequired["capo_fsx.types.backup_id.BackupId"]
    """<p>The ID of the final backup for this file system.</p>"""
    final_backup_tags: NotRequired["capo_fsx.types.tags.Tags"]
    """<p>The set of tags applied to the final backup.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFileSystemWindowsResponse:
    out: DeleteFileSystemWindowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FinalBackupId") is not None:
        out["final_backup_id"] = data["FinalBackupId"]
    if data.get("FinalBackupTags") is not None:
        import capo_fsx.types.tags

        out["final_backup_tags"] = capo_fsx.types.tags._deserialize_aws_json_1_1(
            data["FinalBackupTags"]
        )
    return out
