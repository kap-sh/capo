"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.intent_summary

IntentSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.intent_summary.IntentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntentSummaryList:
    import capo_lex_models_v2.types.intent_summary

    out: IntentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.intent_summary._deserialize_json(item))
    return out
