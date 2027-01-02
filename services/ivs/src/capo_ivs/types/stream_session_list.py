"""Generated from Smithy shape ``com.amazonaws.ivs#StreamSessionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.stream_session_summary

StreamSessionList: TypeAlias = list[
    "capo_ivs.types.stream_session_summary.StreamSessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamSessionList:
    import capo_ivs.types.stream_session_summary

    out: StreamSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.stream_session_summary._deserialize_json(item))
    return out
