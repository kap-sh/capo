"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfJobTemplate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.job_template

__listOfJobTemplate: TypeAlias = list[
    "capo_mediaconvert.types.job_template.JobTemplate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfJobTemplate:
    import capo_mediaconvert.types.job_template

    out: __listOfJobTemplate = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.job_template._deserialize_json(item))
    return out
