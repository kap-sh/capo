"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.iso8601_duration_string
    import capo_mgn.types.life_cycle_last_cutover
    import capo_mgn.types.life_cycle_last_test
    import capo_mgn.types.life_cycle_state


class LifeCycle(TypedDict, closed=True):
    added_to_service_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle added to service date and time.</p>"""
    first_byte_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle replication initiation date and time.</p>"""
    elapsed_replication_duration: NotRequired[
        "capo_mgn.types.iso8601_duration_string.ISO8601DurationString"
    ]
    """<p>Lifecycle elapsed time and duration.</p>"""
    last_seen_by_service_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Lifecycle last seen date and time.</p>"""
    last_test: NotRequired["capo_mgn.types.life_cycle_last_test.LifeCycleLastTest"]
    """<p>Lifecycle last Test.</p>"""
    last_cutover: NotRequired[
        "capo_mgn.types.life_cycle_last_cutover.LifeCycleLastCutover"
    ]
    """<p>Lifecycle last Cutover.</p>"""
    state: NotRequired["capo_mgn.types.life_cycle_state.LifeCycleState"]
    """<p>Lifecycle state.</p>"""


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
    if data.get("lastTest") is not None:
        import capo_mgn.types.life_cycle_last_test

        out["last_test"] = capo_mgn.types.life_cycle_last_test._deserialize_json(
            data["lastTest"]
        )
    if data.get("lastCutover") is not None:
        import capo_mgn.types.life_cycle_last_cutover

        out["last_cutover"] = capo_mgn.types.life_cycle_last_cutover._deserialize_json(
            data["lastCutover"]
        )
    if data.get("state") is not None:
        out["state"] = data["state"]
    return out
