"""Generated from Smithy shape ``com.amazonaws.odb#DatabaseStandbySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.autonomous_database_resource_status


class DatabaseStandbySummary(TypedDict, closed=True):
    availability_domain: NotRequired["str"]
    """<p>The availability domain of the standby Autonomous Database.</p>"""
    lag_time_in_seconds: NotRequired["int"]
    """<p>The time lag, in seconds, between the standby database and the primary database.</p>"""
    status: NotRequired[
        "capo_odb.types.autonomous_database_resource_status.AutonomousDatabaseResourceStatus"
    ]
    """<p>The current status of the standby Autonomous Database.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the current status of the standby Autonomous Database, if applicable.</p>"""
    maintenance_target_component: NotRequired["str"]
    """<p>The component on the standby Autonomous Database that the current maintenance is being applied to.</p>"""
    time_data_guard_role_changed: NotRequired["datetime.datetime"]
    """<p>The date and time when the Oracle Data Guard role of the standby database last changed.</p>"""
    time_disaster_recovery_role_changed: NotRequired["datetime.datetime"]
    """<p>The date and time when the disaster recovery role of the standby database last changed.</p>"""
    time_maintenance_begin: NotRequired["datetime.datetime"]
    """<p>The date and time when the next maintenance of the standby database begins.</p>"""
    time_maintenance_end: NotRequired["datetime.datetime"]
    """<p>The date and time when the next maintenance of the standby database ends.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DatabaseStandbySummary:
    out: DatabaseStandbySummary = {}  # type: ignore[typeddict-item]
    if data.get("availabilityDomain") is not None:
        out["availability_domain"] = data["availabilityDomain"]
    if data.get("lagTimeInSeconds") is not None:
        out["lag_time_in_seconds"] = data["lagTimeInSeconds"]
    if data.get("status") is not None:
        import capo_odb.types.autonomous_database_resource_status

        out["status"] = (
            capo_odb.types.autonomous_database_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("maintenanceTargetComponent") is not None:
        out["maintenance_target_component"] = data["maintenanceTargetComponent"]
    if data.get("timeDataGuardRoleChanged") is not None:
        import datetime

        out["time_data_guard_role_changed"] = datetime.datetime.fromisoformat(
            data["timeDataGuardRoleChanged"].replace("Z", "+00:00")
        )
    if data.get("timeDisasterRecoveryRoleChanged") is not None:
        import datetime

        out["time_disaster_recovery_role_changed"] = datetime.datetime.fromisoformat(
            data["timeDisasterRecoveryRoleChanged"].replace("Z", "+00:00")
        )
    if data.get("timeMaintenanceBegin") is not None:
        import datetime

        out["time_maintenance_begin"] = datetime.datetime.fromisoformat(
            data["timeMaintenanceBegin"].replace("Z", "+00:00")
        )
    if data.get("timeMaintenanceEnd") is not None:
        import datetime

        out["time_maintenance_end"] = datetime.datetime.fromisoformat(
            data["timeMaintenanceEnd"].replace("Z", "+00:00")
        )
    return out
