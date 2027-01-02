"""Generated from Smithy shape ``com.amazonaws.quicksight#NonRepeatingVisualsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.short_restrictive_resource_id

NonRepeatingVisualsList: TypeAlias = list[
    "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NonRepeatingVisualsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NonRepeatingVisualsList:
    return [item for item in data if item is not None]
