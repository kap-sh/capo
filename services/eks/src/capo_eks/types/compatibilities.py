"""Generated from Smithy shape ``com.amazonaws.eks#Compatibilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.compatibility

Compatibilities: TypeAlias = list["capo_eks.types.compatibility.Compatibility"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Compatibilities:
    import capo_eks.types.compatibility

    out: Compatibilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.compatibility.deserialize_json(item))
    return out
