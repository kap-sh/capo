"""Generated from Smithy shape ``com.amazonaws.backup#TieringConfigurationsListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_name_or_wildcard
    import capo_backup.types.tiering_configuration_name
    import capo_backup.types.timestamp


class TieringConfigurationsListMember(TypedDict, closed=True):
    tiering_configuration_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies the tiering configuration.</p>"""
    tiering_configuration_name: NotRequired[
        "capo_backup.types.tiering_configuration_name.TieringConfigurationName"
    ]
    """<p>The unique name of the tiering configuration.</p>"""
    backup_vault_name: NotRequired[
        "capo_backup.types.backup_vault_name_or_wildcard.BackupVaultNameOrWildcard"
    ]
    """<p>The name of the backup vault where the tiering configuration applies. Use <code>*</code> to apply to all backup vaults.</p>"""
    creation_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM.</p>"""
    last_updated_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a tiering configuration was updated, in Unix format and Coordinated Universal Time (UTC). The value of <code>LastUpdatedTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TieringConfigurationsListMember:
    out: TieringConfigurationsListMember = {}  # type: ignore[typeddict-item]
    if data.get("TieringConfigurationArn") is not None:
        out["tiering_configuration_arn"] = data["TieringConfigurationArn"]
    if data.get("TieringConfigurationName") is not None:
        out["tiering_configuration_name"] = data["TieringConfigurationName"]
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    if data.get("CreationTime") is not None:
        import capo_backup.types.timestamp

        out["creation_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_backup.types.timestamp

        out["last_updated_time"] = capo_backup.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    return out
