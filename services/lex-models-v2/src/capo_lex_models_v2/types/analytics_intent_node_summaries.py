"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentNodeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_node_summary

AnalyticsIntentNodeSummaries: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_intent_node_summary.AnalyticsIntentNodeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsIntentNodeSummaries:
    import capo_lex_models_v2.types.analytics_intent_node_summary

    out: AnalyticsIntentNodeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_intent_node_summary._deserialize_json(
                item
            )
        )
    return out
