"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationForOracledbDatabase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.host_name


class ResourceTargetConfigurationForOracledbDatabase(TypedDict, closed=True):
    full_backup_after_days: "int"
    """A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible."""
    full_backup_after_schedule_expression: NotRequired["str"]
    """An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC."""
    backup_channel_count: NotRequired["int"]
    """The number of backup channels to use for the Oracle database."""
    backup_node_host_name: NotRequired["capo_backup_external.types.host_name.HostName"]
    """Hostname of the node to use as the backup leader."""
    log_backup_frequency_in_minutes: NotRequired["int"]
    """If log backup is enabled, the frequency for log backup in minutes"""
    log_retention_on_host_in_hours: NotRequired["int"]
    """The log retention period for the host in hours."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationForOracledbDatabase) -> dict:
    out: dict = {}
    out["FullBackupAfterDays"] = value["full_backup_after_days"]
    if "full_backup_after_schedule_expression" in value:
        out["FullBackupAfterScheduleExpression"] = value[
            "full_backup_after_schedule_expression"
        ]
    if "backup_channel_count" in value:
        out["BackupChannelCount"] = value["backup_channel_count"]
    if "backup_node_host_name" in value:
        out["BackupNodeHostName"] = value["backup_node_host_name"]
    if "log_backup_frequency_in_minutes" in value:
        out["LogBackupFrequencyInMinutes"] = value["log_backup_frequency_in_minutes"]
    if "log_retention_on_host_in_hours" in value:
        out["LogRetentionOnHostInHours"] = value["log_retention_on_host_in_hours"]
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurationForOracledbDatabase:
    out: ResourceTargetConfigurationForOracledbDatabase = {}  # type: ignore[typeddict-item]
    if data.get("FullBackupAfterDays") is not None:
        out["full_backup_after_days"] = data["FullBackupAfterDays"]
    else:
        out["full_backup_after_days"] = 0
    if data.get("FullBackupAfterScheduleExpression") is not None:
        out["full_backup_after_schedule_expression"] = data[
            "FullBackupAfterScheduleExpression"
        ]
    if data.get("BackupChannelCount") is not None:
        out["backup_channel_count"] = data["BackupChannelCount"]
    if data.get("BackupNodeHostName") is not None:
        out["backup_node_host_name"] = data["BackupNodeHostName"]
    if data.get("LogBackupFrequencyInMinutes") is not None:
        out["log_backup_frequency_in_minutes"] = data["LogBackupFrequencyInMinutes"]
    if data.get("LogRetentionOnHostInHours") is not None:
        out["log_retention_on_host_in_hours"] = data["LogRetentionOnHostInHours"]
    return out
