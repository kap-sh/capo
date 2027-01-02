"""Generated from Smithy shape ``com.amazonaws.sfn#AssignedVariables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.variable_name
    import capo_sfn.types.variable_value

AssignedVariables: TypeAlias = dict[
    "capo_sfn.types.variable_name.VariableName",
    "capo_sfn.types.variable_value.VariableValue",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AssignedVariables:
    out: AssignedVariables = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
