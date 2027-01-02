"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.category

CategoryList: TypeAlias = list["capo_agent_registry_control.types.category.Category"]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryList) -> list:
    return list(value)
