"""Generated from Smithy shape ``com.amazonaws.backup#RestoreAccessBackupVaultListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.latest_revoke_request
    import capo_backup.types.timestamp
    import capo_backup.types.vault_state


class RestoreAccessBackupVaultListMember(TypedDict, closed=True):
    restore_access_backup_vault_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>The ARN of the restore access backup vault.</p>"""
    creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the restore access backup vault was created.</p>"""
    approval_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time when the restore access backup vault was approved.</p>"""
    vault_state: NotRequired["capo_backup.types.vault_state.VaultState"]
    """<p>The current state of the restore access backup vault.</p>"""
    latest_revoke_request: NotRequired[
        "capo_backup.types.latest_revoke_request.LatestRevokeRequest"
    ]
    """<p>Information about the latest request to revoke access to this backup vault.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestoreAccessBackupVaultListMember:
    out: RestoreAccessBackupVaultListMember = {}  # type: ignore[typeddict-item]
    if data.get("RestoreAccessBackupVaultArn") is not None:
        out["restore_access_backup_vault_arn"] = data["RestoreAccessBackupVaultArn"]
    if data.get("CreationDate") is not None:
        import capo_backup.types.timestamp

        out["creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("ApprovalDate") is not None:
        import capo_backup.types.timestamp

        out["approval_date"] = capo_backup.types.timestamp._deserialize_json(
            data["ApprovalDate"]
        )
    if data.get("VaultState") is not None:
        import capo_backup.types.vault_state

        out["vault_state"] = capo_backup.types.vault_state._deserialize_json(
            data["VaultState"]
        )
    if data.get("LatestRevokeRequest") is not None:
        import capo_backup.types.latest_revoke_request

        out["latest_revoke_request"] = (
            capo_backup.types.latest_revoke_request._deserialize_json(
                data["LatestRevokeRequest"]
            )
        )
    return out
