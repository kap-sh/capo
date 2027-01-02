"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InterfaceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.interface_relationship

InterfaceDetails: TypeAlias = list[
    "capo_iotsitewise.types.interface_relationship.InterfaceRelationship"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InterfaceDetails:
    import capo_iotsitewise.types.interface_relationship

    out: InterfaceDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.interface_relationship._deserialize_json(item)
        )
    return out
