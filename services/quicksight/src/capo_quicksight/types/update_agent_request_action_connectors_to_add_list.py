"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAgentRequestActionConnectorsToAddList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

UpdateAgentRequestActionConnectorsToAddList: TypeAlias = list[
    "capo_quicksight.types.arn.Arn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentRequestActionConnectorsToAddList) -> list:
    return list(value)
