"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstance``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.agent_version
    import capo_drs.types.arn
    import capo_drs.types.aws_availability_zone
    import capo_drs.types.ec2_instance_id
    import capo_drs.types.ec2_instance_state
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.job_id
    import capo_drs.types.origin_environment
    import capo_drs.types.outpost_arn
    import capo_drs.types.recovery_instance_data_replication_info
    import capo_drs.types.recovery_instance_failback
    import capo_drs.types.recovery_instance_id
    import capo_drs.types.recovery_instance_properties
    import capo_drs.types.source_server_id
    import capo_drs.types.tags_map


class RecoveryInstance(TypedDict, closed=True):
    ec2_instance_id: NotRequired["capo_drs.types.ec2_instance_id.EC2InstanceID"]
    """<p>The EC2 instance ID of the Recovery Instance.</p>"""
    ec2_instance_state: NotRequired[
        "capo_drs.types.ec2_instance_state.EC2InstanceState"
    ]
    """<p>The state of the EC2 instance for this Recovery Instance.</p>"""
    job_id: NotRequired["capo_drs.types.job_id.JobID"]
    """<p>The ID of the Job that created the Recovery Instance.</p>"""
    recovery_instance_id: NotRequired[
        "capo_drs.types.recovery_instance_id.RecoveryInstanceID"
    ]
    """<p>The ID of the Recovery Instance.</p>"""
    source_server_id: NotRequired["capo_drs.types.source_server_id.SourceServerID"]
    """<p>The Source Server ID that this Recovery Instance is associated with.</p>"""
    arn: NotRequired["capo_drs.types.arn.ARN"]
    """<p>The ARN of the Recovery Instance.</p>"""
    tags: NotRequired["capo_drs.types.tags_map.TagsMap"]
    """<p>An array of tags that are associated with the Recovery Instance.</p>"""
    failback: NotRequired[
        "capo_drs.types.recovery_instance_failback.RecoveryInstanceFailback"
    ]
    """<p>An object representing failback related information of the Recovery Instance.</p>"""
    data_replication_info: NotRequired[
        "capo_drs.types.recovery_instance_data_replication_info.RecoveryInstanceDataReplicationInfo"
    ]
    """<p>The Data Replication Info of the Recovery Instance.</p>"""
    recovery_instance_properties: NotRequired[
        "capo_drs.types.recovery_instance_properties.RecoveryInstanceProperties"
    ]
    """<p>Properties of the Recovery Instance machine.</p>"""
    point_in_time_snapshot_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of the Point in Time (PIT) snapshot that this Recovery Instance was launched from.</p>"""
    is_drill: NotRequired["bool"]
    """<p>Whether this Recovery Instance was created for a drill or for an actual Recovery event.</p>"""
    origin_environment: NotRequired[
        "capo_drs.types.origin_environment.OriginEnvironment"
    ]
    """<p>Environment (On Premises / AWS) of the instance that the recovery instance originated from.</p>"""
    origin_availability_zone: NotRequired[
        "capo_drs.types.aws_availability_zone.AwsAvailabilityZone"
    ]
    """<p>AWS availability zone associated with the recovery instance.</p>"""
    agent_version: NotRequired["capo_drs.types.agent_version.AgentVersion"]
    """<p>The version of the DRS agent installed on the recovery instance</p>"""
    source_outpost_arn: NotRequired["capo_drs.types.outpost_arn.OutpostARN"]
    """<p>The ARN of the source Outpost</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstance:
    out: RecoveryInstance = {}  # type: ignore[typeddict-item]
    if data.get("ec2InstanceID") is not None:
        out["ec2_instance_id"] = data["ec2InstanceID"]
    if data.get("ec2InstanceState") is not None:
        out["ec2_instance_state"] = data["ec2InstanceState"]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("recoveryInstanceID") is not None:
        out["recovery_instance_id"] = data["recoveryInstanceID"]
    if data.get("sourceServerID") is not None:
        out["source_server_id"] = data["sourceServerID"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_drs.types.tags_map

        out["tags"] = capo_drs.types.tags_map._deserialize_json(data["tags"])
    if data.get("failback") is not None:
        import capo_drs.types.recovery_instance_failback

        out["failback"] = capo_drs.types.recovery_instance_failback._deserialize_json(
            data["failback"]
        )
    if data.get("dataReplicationInfo") is not None:
        import capo_drs.types.recovery_instance_data_replication_info

        out["data_replication_info"] = (
            capo_drs.types.recovery_instance_data_replication_info._deserialize_json(
                data["dataReplicationInfo"]
            )
        )
    if data.get("recoveryInstanceProperties") is not None:
        import capo_drs.types.recovery_instance_properties

        out["recovery_instance_properties"] = (
            capo_drs.types.recovery_instance_properties._deserialize_json(
                data["recoveryInstanceProperties"]
            )
        )
    if data.get("pointInTimeSnapshotDateTime") is not None:
        out["point_in_time_snapshot_date_time"] = data["pointInTimeSnapshotDateTime"]
    if data.get("isDrill") is not None:
        out["is_drill"] = data["isDrill"]
    if data.get("originEnvironment") is not None:
        out["origin_environment"] = data["originEnvironment"]
    if data.get("originAvailabilityZone") is not None:
        out["origin_availability_zone"] = data["originAvailabilityZone"]
    if data.get("agentVersion") is not None:
        out["agent_version"] = data["agentVersion"]
    if data.get("sourceOutpostArn") is not None:
        out["source_outpost_arn"] = data["sourceOutpostArn"]
    return out


def _redact_sensitive(value: RecoveryInstance) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
