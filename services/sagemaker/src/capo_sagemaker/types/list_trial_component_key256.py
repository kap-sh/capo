"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListTrialComponentKey256``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_key256

ListTrialComponentKey256: TypeAlias = list[
    "capo_sagemaker.types.trial_component_key256.TrialComponentKey256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTrialComponentKey256) -> list:
    return list(value)
