"""Generated from Smithy shape ``com.amazonaws.synthetics#VisualReferencesOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.visual_reference_output

VisualReferencesOutput: TypeAlias = list[
    "capo_synthetics.types.visual_reference_output.VisualReferenceOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VisualReferencesOutput:
    import capo_synthetics.types.visual_reference_output

    out: VisualReferencesOutput = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_synthetics.types.visual_reference_output._deserialize_json(item)
        )
    return out
