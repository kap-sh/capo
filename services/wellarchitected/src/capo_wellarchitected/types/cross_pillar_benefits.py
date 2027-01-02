"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CrossPillarBenefits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.cross_pillar_benefit

CrossPillarBenefits: TypeAlias = list[
    "capo_wellarchitected.types.cross_pillar_benefit.CrossPillarBenefit"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CrossPillarBenefits:
    import capo_wellarchitected.types.cross_pillar_benefit

    out: CrossPillarBenefits = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.cross_pillar_benefit._deserialize_json(item)
        )
    return out
