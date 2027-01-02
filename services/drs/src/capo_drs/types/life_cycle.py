"""Generated from Smithy shape ``com.amazonaws.drs#LifeCycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.iso8601_duration_string
    import capo_drs.types.life_cycle_last_launch


class LifeCycle(TypedDict, closed=True):
    added_to_service_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of when the Source Server was added to the service.</p>"""
    first_byte_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of the first byte that was replicated from the Source Server.</p>"""
    elapsed_replication_duration: NotRequired[
        "capo_drs.types.iso8601_duration_string.ISO8601DurationString"
    ]
    """<p>The amount of time that the Source Server has been replicating for.</p>"""
    last_seen_by_service_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time this Source Server was last seen by the service.</p>"""
    last_launch: NotRequired[
        "capo_drs.types.life_cycle_last_launch.LifeCycleLastLaunch"
    ]
    """<p>An object containing information regarding the last launch of the Source Server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycle:
    out: LifeCycle = {}  # type: ignore[typeddict-item]
    if data.get("addedToServiceDateTime") is not None:
        out["added_to_service_date_time"] = data["addedToServiceDateTime"]
    if data.get("firstByteDateTime") is not None:
        out["first_byte_date_time"] = data["firstByteDateTime"]
    if data.get("elapsedReplicationDuration") is not None:
        out["elapsed_replication_duration"] = data["elapsedReplicationDuration"]
    if data.get("lastSeenByServiceDateTime") is not None:
        out["last_seen_by_service_date_time"] = data["lastSeenByServiceDateTime"]
    if data.get("lastLaunch") is not None:
        import capo_drs.types.life_cycle_last_launch

        out["last_launch"] = capo_drs.types.life_cycle_last_launch._deserialize_json(
            data["lastLaunch"]
        )
    return out
