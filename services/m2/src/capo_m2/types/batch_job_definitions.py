"""Generated from Smithy shape ``com.amazonaws.m2#BatchJobDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.batch_job_definition

BatchJobDefinitions: TypeAlias = list[
    "capo_m2.types.batch_job_definition.BatchJobDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchJobDefinitions:
    import capo_m2.types.batch_job_definition

    out: BatchJobDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.batch_job_definition._deserialize_json(item))
    return out
