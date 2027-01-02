"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_filter

AnalyticsSessionFilters: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_session_filter.AnalyticsSessionFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsSessionFilters) -> list:
    import capo_lex_models_v2.types.analytics_session_filter

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_session_filter._serialize_json(item)
        )
    return out
