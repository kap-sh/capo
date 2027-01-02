"""Generated from Smithy shape ``com.amazonaws.wellarchitected#SelectedPillars``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.selected_pillar

SelectedPillars: TypeAlias = list[
    "capo_wellarchitected.types.selected_pillar.SelectedPillar"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SelectedPillars) -> list:
    import capo_wellarchitected.types.selected_pillar

    out: list = []
    for item in value:
        out.append(capo_wellarchitected.types.selected_pillar._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SelectedPillars:
    import capo_wellarchitected.types.selected_pillar

    out: SelectedPillars = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.selected_pillar._deserialize_json(item))
    return out
