"""Generated from Smithy shape ``com.amazonaws.personalize#FeaturizationParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.parameter_name
    import capo_personalize.types.parameter_value

FeaturizationParameters: TypeAlias = dict[
    "capo_personalize.types.parameter_name.ParameterName",
    "capo_personalize.types.parameter_value.ParameterValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FeaturizationParameters:
    out: FeaturizationParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
