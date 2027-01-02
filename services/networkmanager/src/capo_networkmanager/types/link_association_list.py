"""Generated from Smithy shape ``com.amazonaws.networkmanager#LinkAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.link_association

LinkAssociationList: TypeAlias = list[
    "capo_networkmanager.types.link_association.LinkAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LinkAssociationList:
    import capo_networkmanager.types.link_association

    out: LinkAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.link_association._deserialize_json(item))
    return out
