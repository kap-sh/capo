"""Generated from Smithy shape ``com.amazonaws.synthetics#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.resource_to_tag

ResourceList: TypeAlias = list["capo_synthetics.types.resource_to_tag.ResourceToTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceList) -> list:
    import capo_synthetics.types.resource_to_tag

    out: list = []
    for item in value:
        out.append(capo_synthetics.types.resource_to_tag._serialize_json(item))
    return out
