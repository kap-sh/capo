"""Generated from Smithy shape ``com.amazonaws.controlcatalog#GovernedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.governed_resource

GovernedResources: TypeAlias = list[
    "capo_controlcatalog.types.governed_resource.GovernedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GovernedResources:
    return [item for item in data if item is not None]
