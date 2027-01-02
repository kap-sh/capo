"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Jobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.job

Jobs: TypeAlias = list["capo_elastic_transcoder.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Jobs:
    import capo_elastic_transcoder.types.job

    out: Jobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.job._deserialize_json(item))
    return out
