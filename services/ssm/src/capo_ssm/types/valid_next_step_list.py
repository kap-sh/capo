"""Generated from Smithy shape ``com.amazonaws.ssm#ValidNextStepList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.valid_next_step

ValidNextStepList: TypeAlias = list["capo_ssm.types.valid_next_step.ValidNextStep"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidNextStepList:
    return [item for item in data if item is not None]
