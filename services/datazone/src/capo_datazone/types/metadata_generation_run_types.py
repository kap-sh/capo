"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataGenerationRunTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.metadata_generation_run_type

MetadataGenerationRunTypes: TypeAlias = list[
    "capo_datazone.types.metadata_generation_run_type.MetadataGenerationRunType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataGenerationRunTypes) -> list:
    import capo_datazone.types.metadata_generation_run_type

    out: list = []
    for item in value:
        out.append(
            capo_datazone.types.metadata_generation_run_type._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> MetadataGenerationRunTypes:
    import capo_datazone.types.metadata_generation_run_type

    out: MetadataGenerationRunTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.metadata_generation_run_type._deserialize_json(item)
        )
    return out
