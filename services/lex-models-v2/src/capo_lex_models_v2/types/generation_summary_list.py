"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GenerationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.generation_summary

GenerationSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.generation_summary.GenerationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GenerationSummaryList:
    import capo_lex_models_v2.types.generation_summary

    out: GenerationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.generation_summary._deserialize_json(item))
    return out
