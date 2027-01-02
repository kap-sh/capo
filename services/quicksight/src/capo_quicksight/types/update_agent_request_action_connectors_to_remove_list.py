"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAgentRequestActionConnectorsToRemoveList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

UpdateAgentRequestActionConnectorsToRemoveList: TypeAlias = list[
    "capo_quicksight.types.arn.Arn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentRequestActionConnectorsToRemoveList) -> list:
    return list(value)
