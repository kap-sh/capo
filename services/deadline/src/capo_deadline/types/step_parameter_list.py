"""Generated from Smithy shape ``com.amazonaws.deadline#StepParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_parameter

StepParameterList: TypeAlias = list["capo_deadline.types.step_parameter.StepParameter"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> StepParameterList:
    import capo_deadline.types.step_parameter

    out: StepParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_parameter.deserialize_json(item))
    return out
