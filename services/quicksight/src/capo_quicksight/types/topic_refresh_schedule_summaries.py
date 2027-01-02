"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicRefreshScheduleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_refresh_schedule_summary

TopicRefreshScheduleSummaries: TypeAlias = list[
    "capo_quicksight.types.topic_refresh_schedule_summary.TopicRefreshScheduleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TopicRefreshScheduleSummaries:
    import capo_quicksight.types.topic_refresh_schedule_summary

    out: TopicRefreshScheduleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.topic_refresh_schedule_summary._deserialize_json(item)
        )
    return out
