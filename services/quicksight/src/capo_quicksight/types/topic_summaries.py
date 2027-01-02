"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_summary

TopicSummaries: TypeAlias = list["capo_quicksight.types.topic_summary.TopicSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TopicSummaries:
    import capo_quicksight.types.topic_summary

    out: TopicSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.topic_summary._deserialize_json(item))
    return out
