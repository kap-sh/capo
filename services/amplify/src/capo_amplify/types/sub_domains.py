"""Generated from Smithy shape ``com.amazonaws.amplify#SubDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.sub_domain

SubDomains: TypeAlias = list["capo_amplify.types.sub_domain.SubDomain"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SubDomains:
    import capo_amplify.types.sub_domain

    out: SubDomains = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.sub_domain.deserialize_json(item))
    return out
