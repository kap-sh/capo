"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_result

AnalyticsIntentResults: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_intent_result.AnalyticsIntentResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsIntentResults:
    import capo_lex_models_v2.types.analytics_intent_result

    out: AnalyticsIntentResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_intent_result._deserialize_json(item)
        )
    return out
