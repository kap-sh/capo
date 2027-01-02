"""Generated from Smithy shape ``com.amazonaws.deadline#JobParameterDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.job_parameter_definition

JobParameterDefinitions: TypeAlias = list[
    "capo_deadline.types.job_parameter_definition.JobParameterDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobParameterDefinitions:
    return [item for item in data if item is not None]
