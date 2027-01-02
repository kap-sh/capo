"""Generated from Smithy shape ``com.amazonaws.amplify#DomainAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.domain_association

DomainAssociations: TypeAlias = list[
    "capo_amplify.types.domain_association.DomainAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainAssociations:
    import capo_amplify.types.domain_association

    out: DomainAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.domain_association._deserialize_json(item))
    return out
