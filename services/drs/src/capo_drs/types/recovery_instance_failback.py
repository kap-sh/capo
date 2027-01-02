"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceFailback``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string
    import capo_drs.types.failback_launch_type
    import capo_drs.types.failback_state
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.job_id


class RecoveryInstanceFailback(TypedDict, closed=True):
    failback_client_id: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The ID of the failback client that this Recovery Instance is associated with.</p>"""
    failback_job_id: NotRequired["capo_drs.types.job_id.JobID"]
    """<p>The Job ID of the last failback log for this Recovery Instance.</p>"""
    failback_initiation_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time that the failback initiation started.</p>"""
    state: NotRequired["capo_drs.types.failback_state.FailbackState"]
    """<p>The state of the failback process that this Recovery Instance is in.</p>"""
    agent_last_seen_by_service_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time the agent on the Recovery Instance was last seen by the service.</p>"""
    failback_client_last_seen_by_service_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time that the failback client was last seen by the service.</p>"""
    failback_to_original_server: NotRequired["bool"]
    """<p>Whether we are failing back to the original Source Server for this Recovery Instance.</p>"""
    first_byte_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of the first byte that was replicated from the Recovery Instance.</p>"""
    elapsed_replication_duration: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The amount of time that the Recovery Instance has been replicating for.</p>"""
    failback_launch_type: NotRequired[
        "capo_drs.types.failback_launch_type.FailbackLaunchType"
    ]
    """<p>The launch type (Recovery / Drill) of the last launch for the failback replication of this recovery instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstanceFailback:
    out: RecoveryInstanceFailback = {}  # type: ignore[typeddict-item]
    if data.get("failbackClientID") is not None:
        out["failback_client_id"] = data["failbackClientID"]
    if data.get("failbackJobID") is not None:
        out["failback_job_id"] = data["failbackJobID"]
    if data.get("failbackInitiationTime") is not None:
        out["failback_initiation_time"] = data["failbackInitiationTime"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("agentLastSeenByServiceDateTime") is not None:
        out["agent_last_seen_by_service_date_time"] = data[
            "agentLastSeenByServiceDateTime"
        ]
    if data.get("failbackClientLastSeenByServiceDateTime") is not None:
        out["failback_client_last_seen_by_service_date_time"] = data[
            "failbackClientLastSeenByServiceDateTime"
        ]
    if data.get("failbackToOriginalServer") is not None:
        out["failback_to_original_server"] = data["failbackToOriginalServer"]
    if data.get("firstByteDateTime") is not None:
        out["first_byte_date_time"] = data["firstByteDateTime"]
    if data.get("elapsedReplicationDuration") is not None:
        out["elapsed_replication_duration"] = data["elapsedReplicationDuration"]
    if data.get("failbackLaunchType") is not None:
        out["failback_launch_type"] = data["failbackLaunchType"]
    return out
