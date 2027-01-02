"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#RecommendedIntentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.recommended_intent_summary

RecommendedIntentSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.recommended_intent_summary.RecommendedIntentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendedIntentSummaryList:
    import capo_lex_models_v2.types.recommended_intent_summary

    out: RecommendedIntentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.recommended_intent_summary._deserialize_json(item)
        )
    return out
