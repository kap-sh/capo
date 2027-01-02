"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#StreamSessionSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.stream_session_summary

StreamSessionSummaryList: TypeAlias = list[
    "capo_gameliftstreams.types.stream_session_summary.StreamSessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamSessionSummaryList:
    import capo_gameliftstreams.types.stream_session_summary

    out: StreamSessionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gameliftstreams.types.stream_session_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: StreamSessionSummaryList) -> list[Any]:
    import capo_gameliftstreams.types.stream_session_summary

    return [
        capo_gameliftstreams.types.stream_session_summary._redact_sensitive(item)
        for item in value
    ]
