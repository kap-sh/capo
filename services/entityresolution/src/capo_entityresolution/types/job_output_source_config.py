"""Generated from Smithy shape ``com.amazonaws.entityresolution#JobOutputSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.job_output_source

JobOutputSourceConfig: TypeAlias = list[
    "capo_entityresolution.types.job_output_source.JobOutputSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobOutputSourceConfig:
    import capo_entityresolution.types.job_output_source

    out: JobOutputSourceConfig = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.job_output_source._deserialize_json(item)
        )
    return out
