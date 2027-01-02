"""Generated from Smithy shape ``com.amazonaws.sfn#VariableReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.state_name
    import capo_sfn.types.variable_name_list

VariableReferences: TypeAlias = dict[
    "capo_sfn.types.state_name.StateName",
    "capo_sfn.types.variable_name_list.VariableNameList",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VariableReferences:
    out: VariableReferences = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sfn.types.variable_name_list

        out[key] = capo_sfn.types.variable_name_list._deserialize_aws_json_1_0(value)
    return out
