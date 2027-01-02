"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotReplicasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_replica_summary_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.replica_region


class ListBotReplicasResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>the unique bot IDs in the list of replicated bots.</p>"""
    source_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The source region of the source bots in the list of replicated bots.</p>"""
    bot_replica_summaries: NotRequired[
        "capo_lex_models_v2.types.bot_replica_summary_list.BotReplicaSummaryList"
    ]
    """<p>The summary details for the replicated bots.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotReplicasResponse:
    out: ListBotReplicasResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("sourceRegion") is not None:
        out["source_region"] = data["sourceRegion"]
    if data.get("botReplicaSummaries") is not None:
        import capo_lex_models_v2.types.bot_replica_summary_list

        out["bot_replica_summaries"] = (
            capo_lex_models_v2.types.bot_replica_summary_list._deserialize_json(
                data["botReplicaSummaries"]
            )
        )
    return out
