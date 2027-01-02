"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotAliasReplicasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_replica_summary_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.replica_region


class ListBotAliasReplicasResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique bot ID of the replicated bot created from the source bot alias.</p>"""
    source_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The source region of the replicated bot created from the source bot alias.</p>"""
    replica_region: NotRequired["capo_lex_models_v2.types.replica_region.ReplicaRegion"]
    """<p>The secondary region of the replicated bot created from the source bot alias.</p>"""
    bot_alias_replica_summaries: NotRequired[
        "capo_lex_models_v2.types.bot_alias_replica_summary_list.BotAliasReplicaSummaryList"
    ]
    """<p>The summary information of the replicated bot created from the source bot alias.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>The next token for the replicated bots created from the source bot alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotAliasReplicasResponse:
    out: ListBotAliasReplicasResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("sourceRegion") is not None:
        out["source_region"] = data["sourceRegion"]
    if data.get("replicaRegion") is not None:
        out["replica_region"] = data["replicaRegion"]
    if data.get("botAliasReplicaSummaries") is not None:
        import capo_lex_models_v2.types.bot_alias_replica_summary_list

        out["bot_alias_replica_summaries"] = (
            capo_lex_models_v2.types.bot_alias_replica_summary_list._deserialize_json(
                data["botAliasReplicaSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
