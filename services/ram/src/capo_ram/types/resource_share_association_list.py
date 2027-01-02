"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.resource_share_association

ResourceShareAssociationList: TypeAlias = list[
    "capo_ram.types.resource_share_association.ResourceShareAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceShareAssociationList:
    import capo_ram.types.resource_share_association

    out: ResourceShareAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.resource_share_association._deserialize_json(item))
    return out
