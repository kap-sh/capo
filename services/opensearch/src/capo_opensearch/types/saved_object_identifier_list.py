"""Generated from Smithy shape ``com.amazonaws.opensearch#SavedObjectIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.saved_object_identifier

SavedObjectIdentifierList: TypeAlias = list[
    "capo_opensearch.types.saved_object_identifier.SavedObjectIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavedObjectIdentifierList) -> list:
    import capo_opensearch.types.saved_object_identifier

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.saved_object_identifier._serialize_json(item))
    return out
