"""Generated from Smithy shape ``com.amazonaws.amplify#AssociatedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.associated_resource

AssociatedResources: TypeAlias = list[
    "capo_amplify.types.associated_resource.AssociatedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedResources:
    return [item for item in data if item is not None]
