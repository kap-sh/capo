"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AccessBudgetDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.access_budget_details

AccessBudgetDetailsList: TypeAlias = list[
    "capo_cleanroomsml.types.access_budget_details.AccessBudgetDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessBudgetDetailsList:
    import capo_cleanroomsml.types.access_budget_details

    out: AccessBudgetDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.access_budget_details._deserialize_json(item)
        )
    return out
