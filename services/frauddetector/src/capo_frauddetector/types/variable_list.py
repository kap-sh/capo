"""Generated from Smithy shape ``com.amazonaws.frauddetector#VariableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.variable

VariableList: TypeAlias = list["capo_frauddetector.types.variable.Variable"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VariableList:
    import capo_frauddetector.types.variable

    out: VariableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.variable._deserialize_aws_json_1_1(item))
    return out
