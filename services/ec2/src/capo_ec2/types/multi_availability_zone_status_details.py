"""Generated from Smithy shape ``com.amazonaws.ec2#MultiAvailabilityZoneStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.catchup_progress
    import capo_ec2.types.failover_readiness
    import capo_ec2.types.long
    import capo_ec2.types.replication_data_state


class MultiAvailabilityZoneStatusDetails(TypedDict, closed=True):
    replication_data_state: NotRequired[
        "capo_ec2.types.replication_data_state.ReplicationDataState"
    ]
    """<p>The state of data replication between the active and standby replicas of the volume.</p> <p>Valid values:</p> <ul> <li> <p> <code>in-sync</code>: The standby replica maintains the same data as the active replica.</p> </li> <li> <p> <code>catching-up</code>: Replication has resumed and is catching up on data that was written to the active replica while the volume was out-of-sync.</p> </li> <li> <p> <code>out-of-sync</code>: Replication has stopped and the volume was out-of-sync.</p> </li> <li> <p> <code>insufficient-data</code>: There is not enough data to determine the replication data state.</p> </li> </ul>"""
    failover_readiness: NotRequired[
        "capo_ec2.types.failover_readiness.FailoverReadiness"
    ]
    """<p>The readiness of the volume to fail over to its standby Availability Zone. Failover readiness reflects both the health of the standby Availability Zone infrastructure and the data replication state. This value is based on the most recent metric view and might not reflect the real-time state. If you need to fail over, call <code>FailoverVolumes</code>, which performs a real-time readiness check.</p> <p>Valid values:</p> <ul> <li> <p> <code>ready</code>: The volume can fail over to its standby Availability Zone.</p> </li> <li> <p> <code>not-ready</code>: The volume cannot fail over at this time.</p> </li> <li> <p> <code>insufficient-data</code>: There is not enough data to determine failover readiness.</p> </li> </ul>"""
    catchup_progress: NotRequired["capo_ec2.types.catchup_progress.CatchupProgress"]
    """<p>When <code>replicationDataState</code> is <code>catching-up</code>, the data that was written to the active replica while the volume was out-of-sync is being replicated to the standby replica. This value is the percentage of that data that has been replicated, from 0 to 100.</p>"""
    catchup_total_bytes: NotRequired["capo_ec2.types.long.Long"]
    """<p>When <code>replicationDataState</code> is <code>catching-up</code>, the total number of bytes that were written to the active replica while the volume was out-of-sync and must be replicated to the standby replica. This value does not change during the catch-up. Use <code>catchupProgress</code> to monitor how much has been replicated.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: MultiAvailabilityZoneStatusDetails, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_data_state" in value:
        import capo_ec2.types.replication_data_state

        capo_ec2.types.replication_data_state.serialize_ec2_query(
            value["replication_data_state"], pairs, f"{key_prefix}ReplicationDataState"
        )
    if "failover_readiness" in value:
        import capo_ec2.types.failover_readiness

        capo_ec2.types.failover_readiness.serialize_ec2_query(
            value["failover_readiness"], pairs, f"{key_prefix}FailoverReadiness"
        )
    if "catchup_progress" in value:
        pairs.append((f"{key_prefix}CatchupProgress", str(value["catchup_progress"])))
    if "catchup_total_bytes" in value:
        pairs.append(
            (f"{key_prefix}CatchupTotalBytes", str(value["catchup_total_bytes"]))
        )


def deserialize_ec2_query(el: Element) -> MultiAvailabilityZoneStatusDetails:
    out: MultiAvailabilityZoneStatusDetails = {}  # type: ignore[typeddict-item]
    child_replication_data_state = el.find("replicationDataState")
    if child_replication_data_state is not None:
        import capo_ec2.types.replication_data_state

        out["replication_data_state"] = (
            capo_ec2.types.replication_data_state.deserialize_ec2_query(
                child_replication_data_state
            )
        )
    child_failover_readiness = el.find("failoverReadiness")
    if child_failover_readiness is not None:
        import capo_ec2.types.failover_readiness

        out["failover_readiness"] = (
            capo_ec2.types.failover_readiness.deserialize_ec2_query(
                child_failover_readiness
            )
        )
    child_catchup_progress = el.find("catchupProgress")
    if child_catchup_progress is not None:
        out["catchup_progress"] = int(child_catchup_progress.text or "")
    child_catchup_total_bytes = el.find("catchupTotalBytes")
    if child_catchup_total_bytes is not None:
        out["catchup_total_bytes"] = int(child_catchup_total_bytes.text or "")
    return out
