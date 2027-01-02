"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Pillars``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar

Pillars: TypeAlias = list["capo_wellarchitected.types.pillar.Pillar"]


# --- restJson1 ser/de ---
def _serialize_json(value: Pillars) -> list:
    import capo_wellarchitected.types.pillar

    out: list = []
    for item in value:
        out.append(capo_wellarchitected.types.pillar._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Pillars:
    import capo_wellarchitected.types.pillar

    out: Pillars = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.pillar._deserialize_json(item))
    return out
