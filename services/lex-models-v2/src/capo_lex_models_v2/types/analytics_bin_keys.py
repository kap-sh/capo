"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsBinKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_key

AnalyticsBinKeys: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_bin_key.AnalyticsBinKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsBinKeys:
    import capo_lex_models_v2.types.analytics_bin_key

    out: AnalyticsBinKeys = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.analytics_bin_key._deserialize_json(item))
    return out
