"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotReplicaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_replica_summary

BotReplicaSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_replica_summary.BotReplicaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotReplicaSummaryList:
    import capo_lex_models_v2.types.bot_replica_summary

    out: BotReplicaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.bot_replica_summary._deserialize_json(item))
    return out
