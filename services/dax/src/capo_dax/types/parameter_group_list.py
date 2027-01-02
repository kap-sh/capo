"""Generated from Smithy shape ``com.amazonaws.dax#ParameterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.parameter_group

ParameterGroupList: TypeAlias = list["capo_dax.types.parameter_group.ParameterGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterGroupList:
    import capo_dax.types.parameter_group

    out: ParameterGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.parameter_group._deserialize_aws_json_1_1(item))
    return out
