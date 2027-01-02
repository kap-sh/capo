"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotAliasReplicaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_replica_summary

BotAliasReplicaSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_alias_replica_summary.BotAliasReplicaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotAliasReplicaSummaryList:
    import capo_lex_models_v2.types.bot_alias_replica_summary

    out: BotAliasReplicaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.bot_alias_replica_summary._deserialize_json(item)
        )
    return out
