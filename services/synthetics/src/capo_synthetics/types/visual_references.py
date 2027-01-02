"""Generated from Smithy shape ``com.amazonaws.synthetics#VisualReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.visual_reference_input

VisualReferences: TypeAlias = list[
    "capo_synthetics.types.visual_reference_input.VisualReferenceInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VisualReferences) -> list:
    import capo_synthetics.types.visual_reference_input

    out: list = []
    for item in value:
        out.append(capo_synthetics.types.visual_reference_input._serialize_json(item))
    return out
