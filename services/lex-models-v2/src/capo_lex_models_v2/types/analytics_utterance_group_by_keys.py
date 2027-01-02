"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceGroupByKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_utterance_group_by_key

AnalyticsUtteranceGroupByKeys: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_utterance_group_by_key.AnalyticsUtteranceGroupByKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsUtteranceGroupByKeys:
    import capo_lex_models_v2.types.analytics_utterance_group_by_key

    out: AnalyticsUtteranceGroupByKeys = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_utterance_group_by_key._deserialize_json(
                item
            )
        )
    return out
