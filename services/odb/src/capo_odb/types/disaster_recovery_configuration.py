"""Generated from Smithy shape ``com.amazonaws.odb#DisasterRecoveryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.disaster_recovery_type


class DisasterRecoveryConfiguration(TypedDict, closed=True):
    disaster_recovery_type: NotRequired[
        "capo_odb.types.disaster_recovery_type.DisasterRecoveryType"
    ]
    """<p>The type of disaster recovery configured for the Autonomous Database.</p>"""
    is_replicate_automatic_backups: NotRequired["bool"]
    """<p>Indicates whether automatic backups are replicated to the disaster recovery database.</p>"""
    is_snapshot_standby: NotRequired["bool"]
    """<p>Indicates whether the standby database is a snapshot standby.</p>"""
    time_snapshot_standby_enabled_till: NotRequired["datetime.datetime"]
    """<p>The date and time until which the snapshot standby database remains enabled.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DisasterRecoveryConfiguration:
    out: DisasterRecoveryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("disasterRecoveryType") is not None:
        import capo_odb.types.disaster_recovery_type

        out["disaster_recovery_type"] = (
            capo_odb.types.disaster_recovery_type._deserialize_aws_json_1_0(
                data["disasterRecoveryType"]
            )
        )
    if data.get("isReplicateAutomaticBackups") is not None:
        out["is_replicate_automatic_backups"] = data["isReplicateAutomaticBackups"]
    if data.get("isSnapshotStandby") is not None:
        out["is_snapshot_standby"] = data["isSnapshotStandby"]
    if data.get("timeSnapshotStandbyEnabledTill") is not None:
        import datetime

        out["time_snapshot_standby_enabled_till"] = datetime.datetime.fromisoformat(
            data["timeSnapshotStandbyEnabledTill"].replace("Z", "+00:00")
        )
    return out
