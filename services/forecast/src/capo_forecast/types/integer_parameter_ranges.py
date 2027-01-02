"""Generated from Smithy shape ``com.amazonaws.forecast#IntegerParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.integer_parameter_range

IntegerParameterRanges: TypeAlias = list[
    "capo_forecast.types.integer_parameter_range.IntegerParameterRange"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegerParameterRanges) -> list:
    import capo_forecast.types.integer_parameter_range

    out: list = []
    for item in value:
        out.append(
            capo_forecast.types.integer_parameter_range._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> IntegerParameterRanges:
    import capo_forecast.types.integer_parameter_range

    out: IntegerParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.integer_parameter_range._deserialize_aws_json_1_1(item)
        )
    return out
