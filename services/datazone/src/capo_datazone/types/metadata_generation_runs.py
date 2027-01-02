"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataGenerationRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.metadata_generation_run_item

MetadataGenerationRuns: TypeAlias = list[
    "capo_datazone.types.metadata_generation_run_item.MetadataGenerationRunItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataGenerationRuns:
    import capo_datazone.types.metadata_generation_run_item

    out: MetadataGenerationRuns = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.metadata_generation_run_item._deserialize_json(item)
        )
    return out
