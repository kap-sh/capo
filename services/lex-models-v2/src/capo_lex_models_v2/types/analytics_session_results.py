"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_result

AnalyticsSessionResults: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_session_result.AnalyticsSessionResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsSessionResults:
    import capo_lex_models_v2.types.analytics_session_result

    out: AnalyticsSessionResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_session_result._deserialize_json(item)
        )
    return out
