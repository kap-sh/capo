"""Generated from Smithy shape ``com.amazonaws.glacier#JobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.glacier_job_description

JobList: TypeAlias = list[
    "capo_glacier.types.glacier_job_description.GlacierJobDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobList:
    import capo_glacier.types.glacier_job_description

    out: JobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glacier.types.glacier_job_description._deserialize_json(item))
    return out
