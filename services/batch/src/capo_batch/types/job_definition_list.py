"""Generated from Smithy shape ``com.amazonaws.batch#JobDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_definition

JobDefinitionList: TypeAlias = list["capo_batch.types.job_definition.JobDefinition"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobDefinitionList:
    import capo_batch.types.job_definition

    out: JobDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_definition._deserialize_json(item))
    return out
