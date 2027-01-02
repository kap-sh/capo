"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.target_domain

TargetDomainList: TypeAlias = list["capo_continuum.types.target_domain.TargetDomain"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetDomainList:
    import capo_continuum.types.target_domain

    out: TargetDomainList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.target_domain._deserialize_json(item))
    return out
