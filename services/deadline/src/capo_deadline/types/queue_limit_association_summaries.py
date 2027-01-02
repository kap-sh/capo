"""Generated from Smithy shape ``com.amazonaws.deadline#QueueLimitAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_limit_association_summary

QueueLimitAssociationSummaries: TypeAlias = list[
    "capo_deadline.types.queue_limit_association_summary.QueueLimitAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueLimitAssociationSummaries:
    import capo_deadline.types.queue_limit_association_summary

    out: QueueLimitAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.queue_limit_association_summary._deserialize_json(item)
        )
    return out
