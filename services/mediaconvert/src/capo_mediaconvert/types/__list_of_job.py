"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfJob``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.job

__listOfJob: TypeAlias = list["capo_mediaconvert.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfJob:
    import capo_mediaconvert.types.job

    out: __listOfJob = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.job._deserialize_json(item))
    return out
