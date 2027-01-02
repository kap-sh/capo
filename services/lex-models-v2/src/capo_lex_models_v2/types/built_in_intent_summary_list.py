"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuiltInIntentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.built_in_intent_summary

BuiltInIntentSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.built_in_intent_summary.BuiltInIntentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BuiltInIntentSummaryList:
    import capo_lex_models_v2.types.built_in_intent_summary

    out: BuiltInIntentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.built_in_intent_summary._deserialize_json(item)
        )
    return out
