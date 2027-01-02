"""Generated from Smithy shape ``com.amazonaws.personalize#EventTrackers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.event_tracker_summary

EventTrackers: TypeAlias = list[
    "capo_personalize.types.event_tracker_summary.EventTrackerSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventTrackers:
    import capo_personalize.types.event_tracker_summary

    out: EventTrackers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.event_tracker_summary._deserialize_aws_json_1_1(item)
        )
    return out
