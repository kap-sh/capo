"""Generated from Smithy shape ``com.amazonaws.backup#ListRestoreAccessBackupVaultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.restore_access_backup_vault_list
    import capo_backup.types.string


class ListRestoreAccessBackupVaultsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The pagination token to use in a subsequent request to retrieve the next set of results.</p>"""
    restore_access_backup_vaults: NotRequired[
        "capo_backup.types.restore_access_backup_vault_list.RestoreAccessBackupVaultList"
    ]
    """<p>A list of restore access backup vaults associated with the specified backup vault.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRestoreAccessBackupVaultsOutput:
    out: ListRestoreAccessBackupVaultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RestoreAccessBackupVaults") is not None:
        import capo_backup.types.restore_access_backup_vault_list

        out["restore_access_backup_vaults"] = (
            capo_backup.types.restore_access_backup_vault_list._deserialize_json(
                data["RestoreAccessBackupVaults"]
            )
        )
    return out
