"""Generated from Smithy shape ``com.amazonaws.deadline#QueueEnvironmentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_environment_summary

QueueEnvironmentSummaries: TypeAlias = list[
    "capo_deadline.types.queue_environment_summary.QueueEnvironmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueEnvironmentSummaries:
    import capo_deadline.types.queue_environment_summary

    out: QueueEnvironmentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.queue_environment_summary._deserialize_json(item)
        )
    return out
