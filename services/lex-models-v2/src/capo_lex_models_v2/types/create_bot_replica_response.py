"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateBotReplicaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_replica_status
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.replica_region
    import capo_lex_models_v2.types.timestamp


class CreateBotReplicaResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique bot ID of the replicated bot generated.</p>"""
    replica_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The region of the replicated bot generated.</p>"""
    source_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The source region for the source bot used for the replicated bot generated.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The creation date and time of the replicated bot generated.</p>"""
    bot_replica_status: NotRequired[
        "capo_lex_models_v2.types.bot_replica_status.BotReplicaStatus"
    ]
    """<p>The operational status of the replicated bot generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateBotReplicaResponse:
    out: CreateBotReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("replicaRegion") is not None:
        out["replica_region"] = data["replicaRegion"]
    if data.get("sourceRegion") is not None:
        out["source_region"] = data["sourceRegion"]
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
    return out
