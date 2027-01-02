"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentSpacesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

AgentSpacesList: TypeAlias = list["capo_quicksight.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentSpacesList:
    return [item for item in data if item is not None]
