"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsBinByList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_by_specification

AnalyticsBinByList: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_bin_by_specification.AnalyticsBinBySpecification"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsBinByList) -> list:
    import capo_lex_models_v2.types.analytics_bin_by_specification

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_bin_by_specification._serialize_json(
                item
            )
        )
    return out
