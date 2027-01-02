"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.aggregated_utterances_summary

AggregatedUtterancesSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.aggregated_utterances_summary.AggregatedUtterancesSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregatedUtterancesSummaryList:
    import capo_lex_models_v2.types.aggregated_utterances_summary

    out: AggregatedUtterancesSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.aggregated_utterances_summary._deserialize_json(
                item
            )
        )
    return out
