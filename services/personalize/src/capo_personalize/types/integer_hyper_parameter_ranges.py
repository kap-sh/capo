"""Generated from Smithy shape ``com.amazonaws.personalize#IntegerHyperParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.integer_hyper_parameter_range

IntegerHyperParameterRanges: TypeAlias = list[
    "capo_personalize.types.integer_hyper_parameter_range.IntegerHyperParameterRange"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegerHyperParameterRanges) -> list:
    import capo_personalize.types.integer_hyper_parameter_range

    out: list = []
    for item in value:
        out.append(
            capo_personalize.types.integer_hyper_parameter_range._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> IntegerHyperParameterRanges:
    import capo_personalize.types.integer_hyper_parameter_range

    out: IntegerHyperParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.integer_hyper_parameter_range._deserialize_aws_json_1_1(
                item
            )
        )
    return out
