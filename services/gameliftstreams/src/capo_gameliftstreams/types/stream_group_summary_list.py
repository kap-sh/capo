"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#StreamGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.stream_group_summary

StreamGroupSummaryList: TypeAlias = list[
    "capo_gameliftstreams.types.stream_group_summary.StreamGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamGroupSummaryList:
    import capo_gameliftstreams.types.stream_group_summary

    out: StreamGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gameliftstreams.types.stream_group_summary._deserialize_json(item)
        )
    return out
