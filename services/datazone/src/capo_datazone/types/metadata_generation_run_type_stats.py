"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataGenerationRunTypeStats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.metadata_generation_run_type_stat

MetadataGenerationRunTypeStats: TypeAlias = list[
    "capo_datazone.types.metadata_generation_run_type_stat.MetadataGenerationRunTypeStat"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataGenerationRunTypeStats:
    import capo_datazone.types.metadata_generation_run_type_stat

    out: MetadataGenerationRunTypeStats = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.metadata_generation_run_type_stat._deserialize_json(
                item
            )
        )
    return out
