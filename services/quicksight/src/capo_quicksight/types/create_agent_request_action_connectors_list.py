"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAgentRequestActionConnectorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

CreateAgentRequestActionConnectorsList: TypeAlias = list[
    "capo_quicksight.types.arn.Arn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAgentRequestActionConnectorsList) -> list:
    return list(value)
