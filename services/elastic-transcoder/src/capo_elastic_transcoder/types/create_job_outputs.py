"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#CreateJobOutputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.create_job_output

CreateJobOutputs: TypeAlias = list[
    "capo_elastic_transcoder.types.create_job_output.CreateJobOutput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateJobOutputs) -> list:
    import capo_elastic_transcoder.types.create_job_output

    out: list = []
    for item in value:
        out.append(
            capo_elastic_transcoder.types.create_job_output._serialize_json(item)
        )
    return out
