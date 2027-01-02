"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_source

TrialComponentSources: TypeAlias = list[
    "capo_sagemaker.types.trial_component_source.TrialComponentSource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrialComponentSources:
    import capo_sagemaker.types.trial_component_source

    out: TrialComponentSources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.trial_component_source._deserialize_aws_json_1_1(item)
        )
    return out
