"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotVersionReplicasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_replica_summary_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.replica_region


class ListBotVersionReplicasResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique ID of the bots in the list of replicated bots.</p>"""
    source_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The source region used for the bots in the list of replicated bots.</p>"""
    replica_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The region used for the replicated bots in the list of replicated bots.</p>"""
    bot_version_replica_summaries: NotRequired[
        "capo_lex_models_v2.types.bot_version_replica_summary_list.BotVersionReplicaSummaryList"
    ]
    """<p>The information summary used for the replicated bots in the list of replicated bots.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>The next token used for the replicated bots in the list of replicated bots.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotVersionReplicasResponse:
    out: ListBotVersionReplicasResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("sourceRegion") is not None:
        out["source_region"] = data["sourceRegion"]
    if data.get("replicaRegion") is not None:
        out["replica_region"] = data["replicaRegion"]
    if data.get("botVersionReplicaSummaries") is not None:
        import capo_lex_models_v2.types.bot_version_replica_summary_list

        out["bot_version_replica_summaries"] = (
            capo_lex_models_v2.types.bot_version_replica_summary_list._deserialize_json(
                data["botVersionReplicaSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
