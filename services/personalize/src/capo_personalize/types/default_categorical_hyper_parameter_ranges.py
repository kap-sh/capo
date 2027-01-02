"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultCategoricalHyperParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.default_categorical_hyper_parameter_range

DefaultCategoricalHyperParameterRanges: TypeAlias = list[
    "capo_personalize.types.default_categorical_hyper_parameter_range.DefaultCategoricalHyperParameterRange"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DefaultCategoricalHyperParameterRanges:
    import capo_personalize.types.default_categorical_hyper_parameter_range

    out: DefaultCategoricalHyperParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.default_categorical_hyper_parameter_range._deserialize_aws_json_1_1(
                item
            )
        )
    return out
