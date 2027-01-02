"""Generated from Smithy shape ``com.amazonaws.emr#StepConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.step_config

StepConfigList: TypeAlias = list["capo_emr.types.step_config.StepConfig"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepConfigList) -> list:
    import capo_emr.types.step_config

    out: list = []
    for item in value:
        out.append(capo_emr.types.step_config._serialize_aws_json_1_1(item))
    return out
