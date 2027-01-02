"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentActionConnectorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

AgentActionConnectorsList: TypeAlias = list["capo_quicksight.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentActionConnectorsList:
    return [item for item in data if item is not None]
