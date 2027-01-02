"""Generated from Smithy shape ``com.amazonaws.drs#SourceServer``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.agent_version
    import capo_drs.types.arn
    import capo_drs.types.data_replication_info
    import capo_drs.types.last_launch_result
    import capo_drs.types.life_cycle
    import capo_drs.types.multi_az_enabled_type
    import capo_drs.types.recovery_instance_id
    import capo_drs.types.replication_direction
    import capo_drs.types.source_cloud_properties
    import capo_drs.types.source_network_id
    import capo_drs.types.source_properties
    import capo_drs.types.source_server_arn
    import capo_drs.types.source_server_id
    import capo_drs.types.staging_area
    import capo_drs.types.tags_map


class SourceServer(TypedDict, closed=True):
    source_server_id: NotRequired["capo_drs.types.source_server_id.SourceServerID"]
    """<p>The ID of the Source Server.</p>"""
    arn: NotRequired["capo_drs.types.arn.ARN"]
    """<p>The ARN of the Source Server.</p>"""
    tags: NotRequired["capo_drs.types.tags_map.TagsMap"]
    """<p>The tags associated with the Source Server.</p>"""
    recovery_instance_id: NotRequired[
        "capo_drs.types.recovery_instance_id.RecoveryInstanceID"
    ]
    """<p>The ID of the Recovery Instance associated with this Source Server.</p>"""
    last_launch_result: NotRequired[
        "capo_drs.types.last_launch_result.LastLaunchResult"
    ]
    """<p>The status of the last recovery launch of this Source Server.</p>"""
    data_replication_info: NotRequired[
        "capo_drs.types.data_replication_info.DataReplicationInfo"
    ]
    """<p>The Data Replication Info of the Source Server.</p>"""
    life_cycle: NotRequired["capo_drs.types.life_cycle.LifeCycle"]
    """<p>The lifecycle information of this Source Server.</p>"""
    source_properties: NotRequired["capo_drs.types.source_properties.SourceProperties"]
    """<p>The source properties of the Source Server.</p>"""
    staging_area: NotRequired["capo_drs.types.staging_area.StagingArea"]
    """<p>The staging area of the source server.</p>"""
    source_cloud_properties: NotRequired[
        "capo_drs.types.source_cloud_properties.SourceCloudProperties"
    ]
    """<p>Source cloud properties of the Source Server.</p>"""
    replication_direction: NotRequired[
        "capo_drs.types.replication_direction.ReplicationDirection"
    ]
    """<p>Replication direction of the Source Server.</p>"""
    reversed_direction_source_server_arn: NotRequired[
        "capo_drs.types.source_server_arn.SourceServerARN"
    ]
    """<p>For EC2-originated Source Servers which have been failed over and then failed back, this value will mean the ARN of the Source Server on the opposite replication direction.</p>"""
    source_network_id: NotRequired["capo_drs.types.source_network_id.SourceNetworkID"]
    """<p>ID of the Source Network which is protecting this Source Server's network.</p>"""
    agent_version: NotRequired["capo_drs.types.agent_version.AgentVersion"]
    """<p>The version of the DRS agent installed on the source server</p>"""
    multi_az_enabled_type: NotRequired[
        "capo_drs.types.multi_az_enabled_type.MultiAzEnabledType"
    ]
    """<p>Specifies whether Multi-AZ is enabled for the source server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceServer:
    out: SourceServer = {}  # type: ignore[typeddict-item]
    if data.get("sourceServerID") is not None:
        out["source_server_id"] = data["sourceServerID"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_drs.types.tags_map

        out["tags"] = capo_drs.types.tags_map._deserialize_json(data["tags"])
    if data.get("recoveryInstanceId") is not None:
        out["recovery_instance_id"] = data["recoveryInstanceId"]
    if data.get("lastLaunchResult") is not None:
        out["last_launch_result"] = data["lastLaunchResult"]
    if data.get("dataReplicationInfo") is not None:
        import capo_drs.types.data_replication_info

        out["data_replication_info"] = (
            capo_drs.types.data_replication_info._deserialize_json(
                data["dataReplicationInfo"]
            )
        )
    if data.get("lifeCycle") is not None:
        import capo_drs.types.life_cycle

        out["life_cycle"] = capo_drs.types.life_cycle._deserialize_json(
            data["lifeCycle"]
        )
    if data.get("sourceProperties") is not None:
        import capo_drs.types.source_properties

        out["source_properties"] = capo_drs.types.source_properties._deserialize_json(
            data["sourceProperties"]
        )
    if data.get("stagingArea") is not None:
        import capo_drs.types.staging_area

        out["staging_area"] = capo_drs.types.staging_area._deserialize_json(
            data["stagingArea"]
        )
    if data.get("sourceCloudProperties") is not None:
        import capo_drs.types.source_cloud_properties

        out["source_cloud_properties"] = (
            capo_drs.types.source_cloud_properties._deserialize_json(
                data["sourceCloudProperties"]
            )
        )
    if data.get("replicationDirection") is not None:
        out["replication_direction"] = data["replicationDirection"]
    if data.get("reversedDirectionSourceServerArn") is not None:
        out["reversed_direction_source_server_arn"] = data[
            "reversedDirectionSourceServerArn"
        ]
    if data.get("sourceNetworkID") is not None:
        out["source_network_id"] = data["sourceNetworkID"]
    if data.get("agentVersion") is not None:
        out["agent_version"] = data["agentVersion"]
    if data.get("multiAzEnabledType") is not None:
        out["multi_az_enabled_type"] = data["multiAzEnabledType"]
    return out


def _redact_sensitive(value: SourceServer) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
