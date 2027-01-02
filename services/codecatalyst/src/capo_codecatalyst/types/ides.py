"""Generated from Smithy shape ``com.amazonaws.codecatalyst#Ides``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.ide

Ides: TypeAlias = list["capo_codecatalyst.types.ide.Ide"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ides:
    import capo_codecatalyst.types.ide

    out: Ides = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.ide._deserialize_json(item))
    return out
