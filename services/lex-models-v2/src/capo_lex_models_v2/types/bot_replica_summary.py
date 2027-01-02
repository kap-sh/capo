"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotReplicaSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_replica_status
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.replica_region
    import capo_lex_models_v2.types.timestamp


class BotReplicaSummary(TypedDict, closed=True):
    replica_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The replica region used in the replication statuses summary.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The creation time and date for the replicated bots.</p>"""
    bot_replica_status: NotRequired[
        "capo_lex_models_v2.types.bot_replica_status.BotReplicaStatus"
    ]
    """<p>The operation status for the replicated bot applicable.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>The reasons for the failure for the replicated bot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BotReplicaSummary:
    out: BotReplicaSummary = {}  # type: ignore[typeddict-item]
    if data.get("replicaRegion") is not None:
        out["replica_region"] = data["replicaRegion"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("botReplicaStatus") is not None:
        import capo_lex_models_v2.types.bot_replica_status

        out["bot_replica_status"] = (
            capo_lex_models_v2.types.bot_replica_status._deserialize_json(
                data["botReplicaStatus"]
            )
        )
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    return out
