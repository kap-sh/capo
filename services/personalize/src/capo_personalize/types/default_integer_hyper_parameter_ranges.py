"""Generated from Smithy shape ``com.amazonaws.personalize#DefaultIntegerHyperParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.default_integer_hyper_parameter_range

DefaultIntegerHyperParameterRanges: TypeAlias = list[
    "capo_personalize.types.default_integer_hyper_parameter_range.DefaultIntegerHyperParameterRange"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DefaultIntegerHyperParameterRanges:
    import capo_personalize.types.default_integer_hyper_parameter_range

    out: DefaultIntegerHyperParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.default_integer_hyper_parameter_range._deserialize_aws_json_1_1(
                item
            )
        )
    return out
