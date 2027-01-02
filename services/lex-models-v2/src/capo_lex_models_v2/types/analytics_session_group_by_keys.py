"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionGroupByKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_group_by_key

AnalyticsSessionGroupByKeys: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_session_group_by_key.AnalyticsSessionGroupByKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsSessionGroupByKeys:
    import capo_lex_models_v2.types.analytics_session_group_by_key

    out: AnalyticsSessionGroupByKeys = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_session_group_by_key._deserialize_json(
                item
            )
        )
    return out
