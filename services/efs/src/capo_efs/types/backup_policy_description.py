"""Generated from Smithy shape ``com.amazonaws.efs#BackupPolicyDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.backup_policy


class BackupPolicyDescription(TypedDict, closed=True):
    backup_policy: NotRequired["capo_efs.types.backup_policy.BackupPolicy"]
    """<p>Describes the file system's backup policy, indicating whether automatic backups are turned on or off.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BackupPolicyDescription:
    out: BackupPolicyDescription = {}  # type: ignore[typeddict-item]
    if data.get("BackupPolicy") is not None:
        import capo_efs.types.backup_policy

        out["backup_policy"] = capo_efs.types.backup_policy._deserialize_json(
            data["BackupPolicy"]
        )
    return out
