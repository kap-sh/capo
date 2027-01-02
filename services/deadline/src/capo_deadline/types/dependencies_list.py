"""Generated from Smithy shape ``com.amazonaws.deadline#DependenciesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_id

DependenciesList: TypeAlias = list["capo_deadline.types.step_id.StepId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DependenciesList:
    return [item for item in data if item is not None]
