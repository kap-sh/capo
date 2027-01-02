"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDataReplicationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.aws_availability_zone
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.outpost_arn
    import capo_drs.types.recovery_instance_data_replication_error
    import capo_drs.types.recovery_instance_data_replication_info_replicated_disks
    import capo_drs.types.recovery_instance_data_replication_initiation
    import capo_drs.types.recovery_instance_data_replication_state


class RecoveryInstanceDataReplicationInfo(TypedDict, closed=True):
    lag_duration: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Data replication lag duration.</p>"""
    eta_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>An estimate of when the data replication will be completed.</p>"""
    replicated_disks: NotRequired[
        "capo_drs.types.recovery_instance_data_replication_info_replicated_disks.RecoveryInstanceDataReplicationInfoReplicatedDisks"
    ]
    """<p>The disks that should be replicated.</p>"""
    data_replication_state: NotRequired[
        "capo_drs.types.recovery_instance_data_replication_state.RecoveryInstanceDataReplicationState"
    ]
    """<p>The state of the data replication.</p>"""
    data_replication_initiation: NotRequired[
        "capo_drs.types.recovery_instance_data_replication_initiation.RecoveryInstanceDataReplicationInitiation"
    ]
    """<p>Information about whether the data replication has been initiated.</p>"""
    data_replication_error: NotRequired[
        "capo_drs.types.recovery_instance_data_replication_error.RecoveryInstanceDataReplicationError"
    ]
    """<p>Information about Data Replication</p>"""
    staging_availability_zone: NotRequired[
        "capo_drs.types.aws_availability_zone.AwsAvailabilityZone"
    ]
    """<p>AWS Availability zone into which data is being replicated.</p>"""
    staging_outpost_arn: NotRequired["capo_drs.types.outpost_arn.OutpostARN"]
    """<p>The ARN of the staging Outpost</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstanceDataReplicationInfo:
    out: RecoveryInstanceDataReplicationInfo = {}  # type: ignore[typeddict-item]
    if data.get("lagDuration") is not None:
        out["lag_duration"] = data["lagDuration"]
    if data.get("etaDateTime") is not None:
        out["eta_date_time"] = data["etaDateTime"]
    if data.get("replicatedDisks") is not None:
        import capo_drs.types.recovery_instance_data_replication_info_replicated_disks

        out["replicated_disks"] = (
            capo_drs.types.recovery_instance_data_replication_info_replicated_disks._deserialize_json(
                data["replicatedDisks"]
            )
        )
    if data.get("dataReplicationState") is not None:
        out["data_replication_state"] = data["dataReplicationState"]
    if data.get("dataReplicationInitiation") is not None:
        import capo_drs.types.recovery_instance_data_replication_initiation

        out["data_replication_initiation"] = (
            capo_drs.types.recovery_instance_data_replication_initiation._deserialize_json(
                data["dataReplicationInitiation"]
            )
        )
    if data.get("dataReplicationError") is not None:
        import capo_drs.types.recovery_instance_data_replication_error

        out["data_replication_error"] = (
            capo_drs.types.recovery_instance_data_replication_error._deserialize_json(
                data["dataReplicationError"]
            )
        )
    if data.get("stagingAvailabilityZone") is not None:
        out["staging_availability_zone"] = data["stagingAvailabilityZone"]
    if data.get("stagingOutpostArn") is not None:
        out["staging_outpost_arn"] = data["stagingOutpostArn"]
    return out
