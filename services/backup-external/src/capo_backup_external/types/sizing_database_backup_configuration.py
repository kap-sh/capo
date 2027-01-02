"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingDatabaseBackupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_backup_rule_list


class SizingDatabaseBackupConfiguration(TypedDict, closed=True):
    backup_rules: (
        "capo_backup_external.types.sizing_backup_rule_list.SizingBackupRuleList"
    )
    """The backup rules used in the sizing calculation."""
    full_backup_after_days: "int"
    """The full backup threshold used in the sizing calculation, in days."""
    log_change_rate_percent: NotRequired["float"]
    """The amount of transaction log data that the database generates each day, as a percentage of the database size. Required when a backup rule has `EnableContinuousBackup` set to `true`, and not allowed otherwise."""


# --- restJson1 ser/de ---
def _serialize_json(value: SizingDatabaseBackupConfiguration) -> dict:
    out: dict = {}
    import capo_backup_external.types.sizing_backup_rule_list

    out["BackupRules"] = (
        capo_backup_external.types.sizing_backup_rule_list._serialize_json(
            value["backup_rules"]
        )
    )
    out["FullBackupAfterDays"] = value["full_backup_after_days"]
    if "log_change_rate_percent" in value:
        out["LogChangeRatePercent"] = (
            "NaN"
            if value["log_change_rate_percent"] != value["log_change_rate_percent"]
            else "Infinity"
            if value["log_change_rate_percent"] == float("inf")
            else "-Infinity"
            if value["log_change_rate_percent"] == float("-inf")
            else value["log_change_rate_percent"]
        )
    return out
