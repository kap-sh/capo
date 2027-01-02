"""Generated from Smithy shape ``com.amazonaws.efs#PutBackupPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_efs.types.backup_policy
    import capo_efs.types.file_system_id


class PutBackupPolicyRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>Specifies which EFS file system to update the backup policy for.</p>"""
    backup_policy: "capo_efs.types.backup_policy.BackupPolicy"
    """<p>The backup policy included in the <code>PutBackupPolicy</code> request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutBackupPolicyRequest) -> dict:
    out: dict = {}
    import capo_efs.types.backup_policy

    out["BackupPolicy"] = capo_efs.types.backup_policy._serialize_json(
        value["backup_policy"]
    )
    return out
