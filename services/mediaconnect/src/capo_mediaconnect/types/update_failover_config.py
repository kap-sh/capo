"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFailoverConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.failover_mode
    import capo_mediaconnect.types.source_priority
    import capo_mediaconnect.types.state


class UpdateFailoverConfig(TypedDict, closed=True):
    failover_mode: NotRequired["capo_mediaconnect.types.failover_mode.FailoverMode"]
    """<p> The type of failover you choose for this flow. MERGE combines the source streams into a single stream, allowing graceful recovery from any single-source loss. FAILOVER allows switching between different streams.</p>"""
    recovery_window: NotRequired["int"]
    """<p> Recovery window time to look for dash-7 packets.</p>"""
    source_priority: NotRequired[
        "capo_mediaconnect.types.source_priority.SourcePriority"
    ]
    """<p> The priority you want to assign to a source. You can have a primary stream and a backup stream or two equally prioritized streams.</p>"""
    state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>The state of source failover on the flow. If the state is inactive, the flow can have only one source. If the state is active, the flow can have one or two sources. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFailoverConfig) -> dict:
    out: dict = {}
    if "failover_mode" in value:
        import capo_mediaconnect.types.failover_mode

        out["failoverMode"] = capo_mediaconnect.types.failover_mode._serialize_json(
            value["failover_mode"]
        )
    if "recovery_window" in value:
        out["recoveryWindow"] = value["recovery_window"]
    if "source_priority" in value:
        import capo_mediaconnect.types.source_priority

        out["sourcePriority"] = capo_mediaconnect.types.source_priority._serialize_json(
            value["source_priority"]
        )
    if "state" in value:
        import capo_mediaconnect.types.state

        out["state"] = capo_mediaconnect.types.state._serialize_json(value["state"])
    return out
