"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ResourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.resource

ResourcesList: TypeAlias = list["capo_accessanalyzer.types.resource.Resource"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesList) -> list:
    return list(value)
