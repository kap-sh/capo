"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionReplicaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_replica_summary

BotVersionReplicaSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_version_replica_summary.BotVersionReplicaSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotVersionReplicaSummaryList:
    import capo_lex_models_v2.types.bot_version_replica_summary

    out: BotVersionReplicaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.bot_version_replica_summary._deserialize_json(item)
        )
    return out
