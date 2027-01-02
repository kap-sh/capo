"""Generated from Smithy shape ``com.amazonaws.healthlake#DatastoreBackupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.backup_configuration
    import capo_healthlake.types.health_lake_timestamp


class DatastoreBackupStatus(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_healthlake.types.backup_configuration.BackupConfiguration"
    ]
    """The backup configuration for the data store."""
    backup_enabled_at: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """The time backup was enabled on the data store."""
    earliest_restore_point: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """The earliest point in time the data store can be restored to."""
    latest_restore_point: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """The latest point in time the data store can be restored to."""
    scheduled_permanent_deletion_time: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """The time the retained backup data is scheduled for permanent deletion."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DatastoreBackupStatus:
    out: DatastoreBackupStatus = {}  # type: ignore[typeddict-item]
    if data.get("Configuration") is not None:
        import capo_healthlake.types.backup_configuration

        out["configuration"] = (
            capo_healthlake.types.backup_configuration._deserialize_aws_json_1_0(
                data["Configuration"]
            )
        )
    if data.get("BackupEnabledAt") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["backup_enabled_at"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["BackupEnabledAt"]
            )
        )
    if data.get("EarliestRestorePoint") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["earliest_restore_point"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["EarliestRestorePoint"]
            )
        )
    if data.get("LatestRestorePoint") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["latest_restore_point"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["LatestRestorePoint"]
            )
        )
    if data.get("ScheduledPermanentDeletionTime") is not None:
        import capo_healthlake.types.health_lake_timestamp

        out["scheduled_permanent_deletion_time"] = (
            capo_healthlake.types.health_lake_timestamp._deserialize_aws_json_1_0(
                data["ScheduledPermanentDeletionTime"]
            )
        )
    return out
