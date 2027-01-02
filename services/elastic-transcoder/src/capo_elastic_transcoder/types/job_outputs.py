"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#JobOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.job_output

JobOutputs: TypeAlias = list["capo_elastic_transcoder.types.job_output.JobOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobOutputs:
    import capo_elastic_transcoder.types.job_output

    out: JobOutputs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.job_output._deserialize_json(item))
    return out
