"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#StreamUrlSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.stream_url_summary

StreamUrlSummaryList: TypeAlias = list[
    "capo_gameliftstreams.types.stream_url_summary.StreamUrlSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamUrlSummaryList:
    import capo_gameliftstreams.types.stream_url_summary

    out: StreamUrlSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gameliftstreams.types.stream_url_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: StreamUrlSummaryList) -> list[Any]:
    import capo_gameliftstreams.types.stream_url_summary

    return [
        capo_gameliftstreams.types.stream_url_summary._redact_sensitive(item)
        for item in value
    ]
