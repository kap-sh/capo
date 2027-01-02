"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteBackupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.backup_id
    import capo_fsx.types.backup_lifecycle


class DeleteBackupResponse(TypedDict, closed=True):
    backup_id: NotRequired["capo_fsx.types.backup_id.BackupId"]
    """<p>The ID of the backup that was deleted.</p>"""
    lifecycle: NotRequired["capo_fsx.types.backup_lifecycle.BackupLifecycle"]
    """<p>The lifecycle status of the backup. If the <code>DeleteBackup</code> operation is successful, the status is <code>DELETED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteBackupResponse:
    out: DeleteBackupResponse = {}  # type: ignore[typeddict-item]
    if data.get("BackupId") is not None:
        out["backup_id"] = data["BackupId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.backup_lifecycle

        out["lifecycle"] = capo_fsx.types.backup_lifecycle._deserialize_aws_json_1_1(
            data["Lifecycle"]
        )
    return out
