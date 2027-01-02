"""Generated from Smithy shape ``com.amazonaws.backup#DescribeGlobalSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.global_settings
    import capo_backup.types.timestamp


class DescribeGlobalSettingsOutput(TypedDict, closed=True):
    global_settings: NotRequired["capo_backup.types.global_settings.GlobalSettings"]
    """<p>The status of the flags <code>isCrossAccountBackupEnabled</code>, <code>isMpaEnabled</code> ('Mpa' refers to multi-party approval), and <code>isDelegatedAdministratorEnabled</code>.</p> <ul> <li> <p> <code>isCrossAccountBackupEnabled</code>: Allow accounts in your organization to copy backups to other accounts.</p> </li> <li> <p> <code>isMpaEnabled</code>: Add cross-account access to your organization with the option to assign a Multi-party approval team to a logically air-gapped vault.</p> </li> <li> <p> <code>isDelegatedAdministratorEnabled</code>: Allow Backup to automatically synchronize delegated administrator permissions with Organizations.</p> </li> </ul>"""
    last_update_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that the supported flags were last updated. This update is in Unix format and Coordinated Universal Time (UTC). The value of <code>LastUpdateTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeGlobalSettingsOutput:
    out: DescribeGlobalSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("GlobalSettings") is not None:
        import capo_backup.types.global_settings

        out["global_settings"] = capo_backup.types.global_settings._deserialize_json(
            data["GlobalSettings"]
        )
    if data.get("LastUpdateTime") is not None:
        import capo_backup.types.timestamp

        out["last_update_time"] = capo_backup.types.timestamp._deserialize_json(
            data["LastUpdateTime"]
        )
    return out
