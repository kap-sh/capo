"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultContinuousHyperParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.default_continuous_hyper_parameter_range

DefaultContinuousHyperParameterRanges: TypeAlias = list[
    "capo_personalize.types.default_continuous_hyper_parameter_range.DefaultContinuousHyperParameterRange"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DefaultContinuousHyperParameterRanges:
    import capo_personalize.types.default_continuous_hyper_parameter_range

    out: DefaultContinuousHyperParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.default_continuous_hyper_parameter_range._deserialize_aws_json_1_1(
                item
            )
        )
    return out
