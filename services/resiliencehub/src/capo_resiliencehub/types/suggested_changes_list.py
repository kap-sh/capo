"""Generated from Smithy shape ``com.amazonaws.resiliencehub#SuggestedChangesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.entity_description

SuggestedChangesList: TypeAlias = list[
    "capo_resiliencehub.types.entity_description.EntityDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuggestedChangesList:
    return [item for item in data if item is not None]
