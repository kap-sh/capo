"""Generated from Smithy shape ``com.amazonaws.deadline#QueueFleetAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_fleet_association_summary

QueueFleetAssociationSummaries: TypeAlias = list[
    "capo_deadline.types.queue_fleet_association_summary.QueueFleetAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueFleetAssociationSummaries:
    import capo_deadline.types.queue_fleet_association_summary

    out: QueueFleetAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.queue_fleet_association_summary._deserialize_json(item)
        )
    return out
