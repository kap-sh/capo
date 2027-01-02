"""Generated from Smithy shape ``com.amazonaws.dax#ParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.parameter

ParameterList: TypeAlias = list["capo_dax.types.parameter.Parameter"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterList:
    import capo_dax.types.parameter

    out: ParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.parameter._deserialize_aws_json_1_1(item))
    return out
