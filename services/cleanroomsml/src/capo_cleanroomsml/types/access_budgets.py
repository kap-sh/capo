"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AccessBudgets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.access_budget

AccessBudgets: TypeAlias = list["capo_cleanroomsml.types.access_budget.AccessBudget"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessBudgets:
    import capo_cleanroomsml.types.access_budget

    out: AccessBudgets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanroomsml.types.access_budget._deserialize_json(item))
    return out
