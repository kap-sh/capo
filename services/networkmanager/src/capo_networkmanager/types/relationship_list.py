"""Generated from Smithy shape ``com.amazonaws.networkmanager#RelationshipList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.relationship

RelationshipList: TypeAlias = list[
    "capo_networkmanager.types.relationship.Relationship"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelationshipList:
    import capo_networkmanager.types.relationship

    out: RelationshipList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.relationship._deserialize_json(item))
    return out
