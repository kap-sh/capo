"""Generated from Smithy shape ``com.amazonaws.deadline#JobParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.job_parameter
    import capo_deadline.types.string

JobParameters: TypeAlias = dict[
    "capo_deadline.types.string.String",
    "capo_deadline.types.job_parameter.JobParameter",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: JobParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_deadline.types.job_parameter

        out[key] = capo_deadline.types.job_parameter._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> JobParameters:
    out: JobParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_deadline.types.job_parameter

        out[key] = capo_deadline.types.job_parameter._deserialize_json(value)
    return out
