"""Generated from Smithy shape ``com.amazonaws.panorama#JobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.job

JobList: TypeAlias = list["capo_panorama.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobList:
    import capo_panorama.types.job

    out: JobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.job._deserialize_json(item))
    return out
