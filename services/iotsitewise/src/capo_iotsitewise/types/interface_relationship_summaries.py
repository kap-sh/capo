"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InterfaceRelationshipSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.interface_relationship_summary

InterfaceRelationshipSummaries: TypeAlias = list[
    "capo_iotsitewise.types.interface_relationship_summary.InterfaceRelationshipSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InterfaceRelationshipSummaries:
    import capo_iotsitewise.types.interface_relationship_summary

    out: InterfaceRelationshipSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.interface_relationship_summary._deserialize_json(
                item
            )
        )
    return out
