"""Generated from Smithy shape ``com.amazonaws.wellarchitected#BestPractices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.best_practice

BestPractices: TypeAlias = list["capo_wellarchitected.types.best_practice.BestPractice"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BestPractices:
    import capo_wellarchitected.types.best_practice

    out: BestPractices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.best_practice._deserialize_json(item))
    return out
