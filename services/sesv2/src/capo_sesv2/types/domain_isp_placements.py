"""Generated from Smithy shape ``com.amazonaws.sesv2#DomainIspPlacements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.domain_isp_placement

DomainIspPlacements: TypeAlias = list[
    "capo_sesv2.types.domain_isp_placement.DomainIspPlacement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainIspPlacements:
    import capo_sesv2.types.domain_isp_placement

    out: DomainIspPlacements = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.domain_isp_placement._deserialize_json(item))
    return out
