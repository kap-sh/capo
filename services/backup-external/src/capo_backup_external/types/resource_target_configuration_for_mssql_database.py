"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationForMssqlDatabase``."""

from typing_extensions import NotRequired, TypedDict


class ResourceTargetConfigurationForMssqlDatabase(TypedDict, closed=True):
    full_backup_after_days: "int"
    """A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible."""
    full_backup_after_schedule_expression: NotRequired["str"]
    """An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC."""
    backup_stream_count: NotRequired["int"]
    """Number of parallel streams to use for the backup."""
    is_copy_only_full: "bool"
    """Whether to take a copy-only backup, which does not disturb the normal backup sequence (it does not reset the differential base or truncate the transaction log). Used during migration from another backup solution."""
    log_backup_frequency_in_minutes: NotRequired["int"]
    """If log backup is enabled, the frequency for log backup in minutes"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationForMssqlDatabase) -> dict:
    out: dict = {}
    out["FullBackupAfterDays"] = value["full_backup_after_days"]
    if "full_backup_after_schedule_expression" in value:
        out["FullBackupAfterScheduleExpression"] = value[
            "full_backup_after_schedule_expression"
        ]
    if "backup_stream_count" in value:
        out["BackupStreamCount"] = value["backup_stream_count"]
    out["IsCopyOnlyFull"] = value["is_copy_only_full"]
    if "log_backup_frequency_in_minutes" in value:
        out["LogBackupFrequencyInMinutes"] = value["log_backup_frequency_in_minutes"]
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurationForMssqlDatabase:
    out: ResourceTargetConfigurationForMssqlDatabase = {}  # type: ignore[typeddict-item]
    if data.get("FullBackupAfterDays") is not None:
        out["full_backup_after_days"] = data["FullBackupAfterDays"]
    else:
        out["full_backup_after_days"] = 0
    if data.get("FullBackupAfterScheduleExpression") is not None:
        out["full_backup_after_schedule_expression"] = data[
            "FullBackupAfterScheduleExpression"
        ]
    if data.get("BackupStreamCount") is not None:
        out["backup_stream_count"] = data["BackupStreamCount"]
    if data.get("IsCopyOnlyFull") is not None:
        out["is_copy_only_full"] = data["IsCopyOnlyFull"]
    else:
        out["is_copy_only_full"] = False
    if data.get("LogBackupFrequencyInMinutes") is not None:
        out["log_backup_frequency_in_minutes"] = data["LogBackupFrequencyInMinutes"]
    return out
