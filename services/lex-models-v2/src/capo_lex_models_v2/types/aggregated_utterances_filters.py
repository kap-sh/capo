"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.aggregated_utterances_filter

AggregatedUtterancesFilters: TypeAlias = list[
    "capo_lex_models_v2.types.aggregated_utterances_filter.AggregatedUtterancesFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesFilters) -> list:
    import capo_lex_models_v2.types.aggregated_utterances_filter

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.aggregated_utterances_filter._serialize_json(item)
        )
    return out
