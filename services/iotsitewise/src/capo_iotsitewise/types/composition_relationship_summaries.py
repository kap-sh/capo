"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CompositionRelationshipSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.composition_relationship_summary

CompositionRelationshipSummaries: TypeAlias = list[
    "capo_iotsitewise.types.composition_relationship_summary.CompositionRelationshipSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CompositionRelationshipSummaries:
    import capo_iotsitewise.types.composition_relationship_summary

    out: CompositionRelationshipSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.composition_relationship_summary._deserialize_json(
                item
            )
        )
    return out
