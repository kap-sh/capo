"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CompositionRelationship``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.composition_relationship_item

CompositionRelationship: TypeAlias = list[
    "capo_iotsitewise.types.composition_relationship_item.CompositionRelationshipItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CompositionRelationship:
    import capo_iotsitewise.types.composition_relationship_item

    out: CompositionRelationship = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.composition_relationship_item._deserialize_json(item)
        )
    return out
