"""Generated from Smithy shape ``com.amazonaws.emr#StepStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.step_state

StepStateList: TypeAlias = list["capo_emr.types.step_state.StepState"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepStateList) -> list:
    import capo_emr.types.step_state

    out: list = []
    for item in value:
        out.append(capo_emr.types.step_state._serialize_aws_json_1_1(item))
    return out
