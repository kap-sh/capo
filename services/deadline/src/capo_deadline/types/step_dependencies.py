"""Generated from Smithy shape ``com.amazonaws.deadline#StepDependencies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.step_dependency

StepDependencies: TypeAlias = list["capo_deadline.types.step_dependency.StepDependency"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepDependencies:
    import capo_deadline.types.step_dependency

    out: StepDependencies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.step_dependency._deserialize_json(item))
    return out
