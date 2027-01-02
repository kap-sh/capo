"""Generated from Smithy shape ``com.amazonaws.mediaconnect#FailoverConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.failover_mode
    import capo_mediaconnect.types.source_priority
    import capo_mediaconnect.types.state


class FailoverConfig(TypedDict, closed=True):
    failover_mode: NotRequired["capo_mediaconnect.types.failover_mode.FailoverMode"]
    """<p> The type of failover you choose for this flow. MERGE combines the source streams into a single stream, allowing graceful recovery from any single-source loss. FAILOVER allows switching between different streams.</p>"""
    recovery_window: NotRequired["int"]
    """<p> Search window time to look for dash-7 packets.</p>"""
    source_priority: NotRequired[
        "capo_mediaconnect.types.source_priority.SourcePriority"
    ]
    """<p> The priority you want to assign to a source. You can have a primary stream and a backup stream or two equally prioritized streams.</p>"""
    state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>The state of source failover on the flow. If the state is inactive, the flow can have only one source. If the state is active, the flow can have one or two sources. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FailoverConfig) -> dict:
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


def _deserialize_json(data: dict) -> FailoverConfig:
    out: FailoverConfig = {}  # type: ignore[typeddict-item]
    if data.get("failoverMode") is not None:
        import capo_mediaconnect.types.failover_mode

        out["failover_mode"] = capo_mediaconnect.types.failover_mode._deserialize_json(
            data["failoverMode"]
        )
    if data.get("recoveryWindow") is not None:
        out["recovery_window"] = data["recoveryWindow"]
    if data.get("sourcePriority") is not None:
        import capo_mediaconnect.types.source_priority

        out["source_priority"] = (
            capo_mediaconnect.types.source_priority._deserialize_json(
                data["sourcePriority"]
            )
        )
    if data.get("state") is not None:
        import capo_mediaconnect.types.state

        out["state"] = capo_mediaconnect.types.state._deserialize_json(data["state"])
    return out
