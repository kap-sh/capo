"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfJobEngineVersion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.job_engine_version

__listOfJobEngineVersion: TypeAlias = list[
    "capo_mediaconvert.types.job_engine_version.JobEngineVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfJobEngineVersion:
    import capo_mediaconvert.types.job_engine_version

    out: __listOfJobEngineVersion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.job_engine_version._deserialize_json(item))
    return out
