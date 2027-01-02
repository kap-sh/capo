"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarDifferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_difference

PillarDifferences: TypeAlias = list[
    "capo_wellarchitected.types.pillar_difference.PillarDifference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PillarDifferences:
    import capo_wellarchitected.types.pillar_difference

    out: PillarDifferences = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.pillar_difference._deserialize_json(item))
    return out
