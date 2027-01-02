"""Generated from Smithy shape ``com.amazonaws.deadline#TaskParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.string
    import capo_deadline.types.task_parameter_value

TaskParameters: TypeAlias = dict[
    "capo_deadline.types.string.String",
    "capo_deadline.types.task_parameter_value.TaskParameterValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskParameters:
    out: TaskParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_deadline.types.task_parameter_value

        out[key] = capo_deadline.types.task_parameter_value._deserialize_json(value)
    return out
