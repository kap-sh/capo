"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#CallAnalyticsEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.call_analytics_entity

CallAnalyticsEntityList: TypeAlias = list[
    "capo_transcribe_streaming.types.call_analytics_entity.CallAnalyticsEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CallAnalyticsEntityList:
    import capo_transcribe_streaming.types.call_analytics_entity

    out: CallAnalyticsEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.call_analytics_entity._deserialize_json(
                item
            )
        )
    return out
